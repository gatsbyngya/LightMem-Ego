from __future__ import annotations

import base64
import io
import json
from pathlib import Path
import sys

from fastapi.testclient import TestClient
from PIL import Image
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
BACKEND_DIR = REPO_ROOT / "src" / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))


def _make_jpeg_bytes(color: tuple[int, int, int]) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (64, 48), color=color).save(buf, format="JPEG")
    return buf.getvalue()


@pytest.mark.skipif(sys.platform == "win32", reason="EM2Mem Online file locks use Unix fcntl")
def test_workspace_cross_task_consolidation_and_isolation(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Task A writes screenshots & structured actions -> consolidates to M_lt -> Task B resumes & recalls."""
    from main import create_app

    sessions_dir = tmp_path / "online_sessions"
    monkeypatch.setenv("LIGHTMEM_MEDIA_ROOT", str(sessions_dir))
    monkeypatch.setenv("EM2MEM_FRAME_STREAM_ENQUEUE_REFINE", "0")
    monkeypatch.setenv("EM2MEM_MEMORY_GENERATION_BACKEND", "rule")

    app = create_app(include_legacy=False, repo_root=REPO_ROOT, db_path=tmp_path / "workspace_test.sqlite3")
    try:
        with TestClient(app) as tc:
            # 1. Start Workspace Alpha (Task A)
            r_a = tc.post(
                "/v2/sessions",
                json={
                    "workspace_id": "desk_alpha",
                    "harness_id": "em2mem_online",
                    "model_id": "mock-vlm",
                    "transport_id": "http_frame_audio",
                },
            )
            assert r_a.status_code == 200, r_a.text
            sess_a = r_a.json()["session"]
            sid_a = sess_a["session_id"]
            assert sess_a["workspace_id"] == "desk_alpha"
            assert sess_a["resumed"] is False

            # Upload screenshot via HTTP frames endpoint and capture payload_ref
            img_a1 = _make_jpeg_bytes((20, 120, 220))
            fr = tc.post(
                f"/v2/sessions/{sid_a}/frames",
                files={"frame": ("step1.jpg", img_a1, "image/jpeg")},
                data={"sequence_id": "1", "source_id": "cua_capture", "stream_id": "screen/desktop"},
            )
            assert fr.status_code == 200, fr.text
            frame_ref_a1 = fr.json()["payload_ref"]
            assert frame_ref_a1

            # Submit structured CUA observation referencing the uploaded frame
            obs_a1 = tc.post(
                f"/v2/sessions/{sid_a}/cua/observations",
                json={
                    "task_run_id": "task_a",
                    "kind": "agent_action",
                    "app": "LibreOffice Calc",
                    "instruction": "Export Q4 finance report to CSV",
                    "action": {"type": "click", "target": "Export CSV"},
                    "result": "Saved to /home/user/reports/q4_finance_2026.csv",
                    "screenshot_ref": frame_ref_a1,
                },
            )
            assert obs_a1.status_code == 200, obs_a1.text
            assert obs_a1.json()["frame_ref"] == frame_ref_a1
            assert obs_a1.json()["event_id"].startswith("note_")

            # Also submit an observation with inline base64 screenshot
            img_a2 = _make_jpeg_bytes((220, 80, 40))
            obs_a2 = tc.post(
                f"/v2/sessions/{sid_a}/cua/observations",
                json={
                    "task_run_id": "task_a",
                    "kind": "error",
                    "app": "Terminal",
                    "instruction": "Run upload script",
                    "action": {"type": "command", "value": "python upload_report.py"},
                    "result": "ConnectionRefusedError on port 9443",
                    "screenshot_base64": base64.b64encode(img_a2).decode("ascii"),
                },
            )
            assert obs_a2.status_code == 200, obs_a2.text
            assert obs_a2.json()["frame_ref"]

            # Consolidate Task A (short task < 30s) into M_lt using seal_tail=True
            cons_a = tc.post(
                f"/v2/sessions/{sid_a}/memories/consolidate",
                json={
                    "seal_tail": True,
                    "backend": "rule",
                    "generation_backend": "rule",
                    "update_em2mem": True,
                    "skip_semantic": True,
                    "skip_visual_embedding": True,
                },
            )
            assert cons_a.status_code == 200, cons_a.text
            cons_payload = cons_a.json()["consolidation"]
            assert cons_payload["generated_episode_count"] >= 1
            assert cons_payload["updated_em2mem"] is True

            # Stop session after Task A finishes
            assert tc.post(f"/v2/sessions/{sid_a}/stop").status_code == 200

            # Stopped session status should still be readable and show M_lt ready
            st_stopped = tc.get(f"/v2/sessions/{sid_a}/memories/status")
            assert st_stopped.status_code == 200, st_stopped.text
            assert st_stopped.json()["m_lt_ready"] is True
            assert st_stopped.json()["episodic_count"] >= 1

            # 2. Create completely separate Workspace Beta and verify strict isolation
            r_beta = tc.post(
                "/v2/sessions",
                json={
                    "workspace_id": "desk_beta",
                    "harness_id": "em2mem_online",
                    "model_id": "mock-vlm",
                    "transport_id": "http_frame_audio",
                },
            )
            assert r_beta.status_code == 200
            sid_beta = r_beta.json()["session"]["session_id"]
            assert sid_beta != sid_a
            beta_mems = tc.get(f"/v2/sessions/{sid_beta}/memories").json()["memories"]
            assert not any("q4_finance_2026" in m["content"] for m in beta_mems)
            beta_qa = tc.post(
                f"/v2/sessions/{sid_beta}/query",
                json={"question": "Where was q4_finance_2026.csv saved?"},
            )
            assert beta_qa.status_code == 200
            assert "q4_finance_2026" not in beta_qa.json()["answer"]

            # 3. Resume Workspace Alpha for independent Task B
            r_b = tc.post(
                "/v2/sessions",
                json={
                    "workspace_id": "desk_alpha",
                    "harness_id": "em2mem_online",
                    "model_id": "mock-vlm",
                    "transport_id": "http_frame_audio",
                },
            )
            assert r_b.status_code == 200, r_b.text
            sess_b = r_b.json()["session"]
            assert sess_b["session_id"] == sid_a
            assert sess_b["resumed"] is True

            # Task B queries Task A's export path & evidence frame
            qa_b = tc.post(
                f"/v2/sessions/{sid_a}/query",
                json={"question": "Where was q4_finance_2026.csv saved?"},
            )
            assert qa_b.status_code == 200, qa_b.text
            qa_body = qa_b.json()
            assert "q4_finance_2026.csv" in qa_body["answer"]
            ev_frames = qa_body["metadata"].get("evidence_frames") or []
            assert any(f.get("path") == frame_ref_a1 for f in ev_frames)

            # Verify evidence frame bytes are retrievable via session media endpoint
            media_resp = tc.get(f"/v2/sessions/{sid_a}/media/{frame_ref_a1}")
            assert media_resp.status_code == 200
            assert media_resp.content == img_a1

            # Task B writes a new observation and verifies monotonic timeline >= 30.0s
            obs_b1 = tc.post(
                f"/v2/sessions/{sid_a}/cua/observations",
                json={
                    "task_run_id": "task_b",
                    "kind": "agent_action",
                    "app": "Slack",
                    "instruction": "Share report path with finance team",
                    "action": {"type": "send_message", "target": "#finance"},
                    "result": "Posted link to /home/user/reports/q4_finance_2026.csv",
                },
            )
            assert obs_b1.status_code == 200, obs_b1.text
            assert float(obs_b1.json()["timeline_seconds"]) >= 30.0

            # Consolidate Task B -> M_lt should now have >= 2 episodic windows without overwriting Task A
            cons_b = tc.post(
                f"/v2/sessions/{sid_a}/memories/consolidate",
                json={
                    "seal_tail": True,
                    "backend": "rule",
                    "generation_backend": "rule",
                    "update_em2mem": True,
                    "skip_semantic": True,
                    "skip_visual_embedding": True,
                },
            )
            assert cons_b.status_code == 200, cons_b.text
            assert cons_b.json()["consolidation"]["generated_episode_count"] >= 1

            st_final = tc.get(f"/v2/sessions/{sid_a}/memories/status").json()
            assert st_final["episodic_count"] >= 2
            captions_path = sessions_dir / sid_a / "em2mem" / "caption_root" / f"{sid_a}_30sec.json"
            captions = json.loads(captions_path.read_text(encoding="utf-8"))
            assert len(captions) >= 2
            all_caption_text = "\n".join(str(c.get("caption", "")) for c in captions)
            assert "q4_finance_2026.csv" in all_caption_text
            assert "Slack" in all_caption_text
    finally:
        app.state.platform.close()


def test_zero_duration_boundary_events_not_dropped():
    """Zero-duration notes at exact 30s boundaries (0.0, 30.0) must still bucket into windows."""
    if sys.platform == "win32":
        pytest.skip("MSTStore uses Unix fcntl")
    from harnesses.em2mem_online.memory.short_term.refine_status import build_refined_ready_windows

    class _DummyStore:
        session_id = "s_boundary"

        def get_state(self):
            return {"last_processed_time": 60.0}

    events = [
        {"event_id": "e0", "start_time": 0.0, "end_time": 0.0, "status": "refined"},
        {"event_id": "e30", "start_time": 30.0, "end_time": 30.0, "status": "refined"},
    ]
    windows, summary = build_refined_ready_windows(_DummyStore(), window_seconds=30.0, events=events, seal_tail=True)
    assert len(windows) == 2
    assert windows[0]["event_ids"] == ["e0"]
    assert windows[0]["ready_for_30s_episodic"] is True
    assert windows[1]["event_ids"] == ["e30"]
    assert windows[1]["ready_for_30s_episodic"] is True
    assert summary["ready_30s_window_count"] == 2
