from __future__ import annotations

"""Generic MCP Client + Deterministic CUA Desktop Trajectory Replay & Benchmark.

Verifies the complete cross-task long-term memory loop over real MCP stdio transport:
  1. Task A (Workspace Alpha): Upload rendered desktop screenshots over HTTP + record structured CUA
     actions via MCP -> consolidate short-term memory (M_st) into long-term memory (M_lt).
  2. Workspace Isolation Check (Workspace Beta): Verify a separate workspace sees zero Alpha memory.
  3. Task B (Fresh MCP Client session resuming Workspace Alpha): Recall export paths, errors, and
     user preferences from Task A, fetch verifiable ImageContent evidence frames, inspect semantic
     routines, and verify negative-control handling.
"""

import argparse
import asyncio
import base64
import io
import json
import os
from pathlib import Path
import statistics
import sys
import time
from typing import Any
import uuid

from mcp import ClientSession, StdioServerParameters, stdio_client
from PIL import Image, ImageDraw

MCP_ROOT = Path(__file__).resolve().parents[1]
if str(MCP_ROOT) not in sys.path:
    sys.path.insert(0, str(MCP_ROOT))

from collectors.desktop_bridge import DesktopCaptureBridge


def _render_desktop_frame(title: str, lines: list[str], *, bg: tuple[int, int, int]) -> bytes:
    """Render a crisp synthetic desktop screenshot with readable UI text for VLM/evidence verification."""
    img = Image.new("RGB", (1280, 720), color=bg)
    draw = ImageDraw.Draw(img)
    # Top window chrome bar
    draw.rectangle([(0, 0), (1280, 56)], fill=(30, 34, 42))
    draw.text((24, 18), f"Desktop CUA Window :: {title}", fill=(240, 244, 250))
    # Main content card
    draw.rectangle([(48, 96), (1232, 668)], fill=(250, 251, 253), outline=(180, 190, 205), width=2)
    y = 132
    for line in lines:
        draw.text((84, y), line, fill=(24, 28, 36))
        y += 42
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=88)
    return buf.getvalue()


def _parse_tool_json(result: Any) -> dict[str, Any]:
    for block in result.content:
        if getattr(block, "type", None) == "text" and getattr(block, "text", None):
            return json.loads(block.text)
    return {}


async def _call_tool(session: ClientSession, name: str, args: dict[str, Any]) -> tuple[dict[str, Any], list[Any], float]:
    t0 = time.perf_counter()
    res = await session.call_tool(name, args)
    latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    return _parse_tool_json(res), list(res.content), latency_ms


def _server_params(base_url: str, python_exe: str, model_id: str | None) -> StdioServerParameters:
    env = dict(os.environ)
    env["LIGHTMEM_BASE_URL"] = base_url
    env["PYTHONPATH"] = str(MCP_ROOT) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    if model_id:
        env["LIGHTMEM_MODEL_ID"] = model_id
    return StdioServerParameters(
        command=python_exe,
        args=["-m", "lightmem_mcp", "--transport", "stdio", "--base-url", base_url],
        env=env,
    )


async def run_replay_benchmark(
    *,
    base_url: str,
    python_exe: str,
    model_id: str | None,
    workspace_prefix: str,
    skip_semantic: bool,
    skip_visual_embedding: bool,
    backend_mode: str,
    generation_backend: str | None,
    save_evidence_dir: Path | None,
) -> dict[str, Any]:
    run_tag = uuid.uuid4().hex[:6]
    ws_alpha = f"{workspace_prefix}_alpha_{run_tag}"
    ws_beta = f"{workspace_prefix}_beta_{run_tag}"
    params = _server_params(base_url, python_exe, model_id)

    trajectory = [
        {
            "app": "LibreOffice Calc",
            "kind": "agent_action",
            "instruction": "Export Q4 2026 revenue report as CSV",
            "action": {"type": "click", "target": "File -> Export CSV"},
            "result": "Saved file to D:/Work/Reports/2026-Q4/Q4_2026_Revenue.csv",
            "screen_title": "LibreOffice Calc - Q4_2026_Revenue.ods",
            "screen_lines": [
                "Spreadsheet: Q4_2026_Revenue.ods",
                "Action: Export CSV Completed",
                "Output Path: D:/Work/Reports/2026-Q4/Q4_2026_Revenue.csv",
                "Encoding: UTF-8 CSV with BOM",
            ],
            "bg": (225, 236, 248),
        },
        {
            "app": "Settings",
            "kind": "agent_action",
            "instruction": "Configure workspace display and export defaults",
            "action": {"type": "select", "target": "Theme=Dark Mode, ExportFormat=UTF-8 CSV with BOM"},
            "result": "Saved user preference: Dark Mode enabled, default export format UTF-8 CSV with BOM",
            "screen_title": "Workspace Settings",
            "screen_lines": [
                "User Preferences Updated",
                "UI Theme: Dark Mode (Always On)",
                "Default Spreadsheet Export: UTF-8 CSV with BOM",
                "Default Export Folder: D:/Work/Reports/2026-Q4/",
            ],
            "bg": (232, 228, 245),
        },
        {
            "app": "Terminal",
            "kind": "error",
            "instruction": "Run production report sync script",
            "action": {"type": "command", "value": "python sync_reports.py --env prod"},
            "result": "Failed with HTTP 503 Gateway Timeout connecting to https://analytics.internal:9443/upload",
            "screen_title": "Terminal - sync_reports.py",
            "screen_lines": [
                "$ python sync_reports.py --env prod",
                "Uploading D:/Work/Reports/2026-Q4/Q4_2026_Revenue.csv ...",
                "ERROR: HTTP 503 Gateway Timeout",
                "Endpoint: https://analytics.internal:9443/upload",
            ],
            "bg": (248, 226, 226),
        },
    ]

    report: dict[str, Any] = {
        "base_url": base_url,
        "workspace_alpha": ws_alpha,
        "workspace_beta": ws_beta,
        "model_id": model_id,
    }

    # =========================================================================
    # Phase 1: Task A (MCP Client Session #1) — Write screenshots + actions -> Consolidate M_lt
    # =========================================================================
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as mcp_a:
            await mcp_a.initialize()
            listed = await mcp_a.list_tools()
            report["mcp_tools_discovered"] = sorted(t.name for t in listed.tools)

            start_a, _, start_a_ms = await _call_tool(
                mcp_a,
                "start_memory_session",
                {
                    "workspace_id": ws_alpha,
                    "task_run_id": "task_a_export_and_sync",
                    "task_goal": "Export Q4 2026 revenue report, set export preferences, and run sync script",
                },
            )
            assert start_a.get("status") == "ok", f"start_memory_session failed: {start_a}"
            sid_alpha = start_a["session_id"]
            report["session_alpha"] = sid_alpha
            report["start_task_a_ms"] = start_a_ms

            bridge = DesktopCaptureBridge(start_a["frame_upload_url"])
            step_records = []
            try:
                for idx, step in enumerate(trajectory, start=1):
                    frame_bytes = _render_desktop_frame(step["screen_title"], step["screen_lines"], bg=step["bg"])
                    upload = await bridge.upload_frame(frame_bytes, filename=f"task_a_step_{idx}.jpg")
                    obs_res, _, obs_ms = await _call_tool(
                        mcp_a,
                        "record_observation",
                        {
                            "task_run_id": "task_a_export_and_sync",
                            "kind": step["kind"],
                            "app": step["app"],
                            "instruction": step["instruction"],
                            "action": step["action"],
                            "result": step["result"],
                            "screenshot_ref": upload["payload_ref"],
                            "timestamp_ms": upload["timestamp_ms"],
                        },
                    )
                    assert obs_res.get("accepted") is True, f"record_observation failed: {obs_res}"
                    step_records.append(
                        {
                            "step": idx,
                            "app": step["app"],
                            "upload_ms": upload["upload_latency_ms"],
                            "mcp_record_ms": obs_ms,
                            "event_id": obs_res.get("event_id"),
                            "frame_ref": upload["payload_ref"],
                        }
                    )
                    await asyncio.sleep(0.35)
            finally:
                await bridge.aclose()

            report["task_a_steps"] = step_records

            finish_args: dict[str, Any] = {
                "consolidate": True,
                "wait": True,
                "stop_session": True,
                "skip_semantic": skip_semantic,
                "skip_visual_embedding": skip_visual_embedding,
                "backend": backend_mode,
            }
            if generation_backend:
                finish_args["generation_backend"] = generation_backend
            fin_a, _, fin_a_ms = await _call_tool(mcp_a, "finish_memory_session", finish_args)
            assert fin_a.get("status") == "ok", f"finish_memory_session failed: {fin_a}"
            report["consolidation_ms"] = fin_a_ms
            report["post_task_a_status"] = fin_a.get("memory_status")

    # =========================================================================
    # Phase 2: Workspace Isolation Check (Fresh MCP Client on Workspace Beta)
    # =========================================================================
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as mcp_beta:
            await mcp_beta.initialize()
            start_beta, _, _ = await _call_tool(
                mcp_beta,
                "start_memory_session",
                {"workspace_id": ws_beta, "task_run_id": "task_beta_isolation_check"},
            )
            sid_beta = start_beta["session_id"]
            beta_q, _, beta_q_ms = await _call_tool(
                mcp_beta,
                "search_screen_memory",
                {"query": "Where did I save Q4_2026_Revenue.csv?"},
            )
            beta_text = json.dumps(beta_q, ensure_ascii=False)
            leaked = ("Q4_2026_Revenue" in beta_text) or ("9443" in beta_text)
            report["workspace_isolation"] = {
                "session_beta": sid_beta,
                "distinct_session": sid_beta != sid_alpha,
                "leaked_alpha_data": leaked,
                "passed": (sid_beta != sid_alpha) and (not leaked),
                "query_ms": beta_q_ms,
            }

    # =========================================================================
    # Phase 3: Task B (Fresh MCP Client resuming Workspace Alpha) — Cross-Task Recall & Evidence
    # =========================================================================
    queries = [
        {
            "id": "q1_export_path",
            "query": "Where did I save the Q4 2026 revenue report CSV?",
            "expected_any": ["Q4_2026_Revenue.csv", "2026-Q4"],
            "expect_positive": True,
        },
        {
            "id": "q2_terminal_error",
            "query": "What error happened when running sync_reports.py in Terminal?",
            "expected_any": ["503", "9443", "Gateway Timeout"],
            "expect_positive": True,
        },
        {
            "id": "q3_user_preference",
            "query": "What UI theme and default export format did I configure in Settings?",
            "expected_any": ["Dark Mode", "UTF-8"],
            "expect_positive": True,
        },
        {
            "id": "q4_negative_control",
            "query": "What was the ANA flight confirmation code I booked to Tokyo?",
            "expected_any": [],
            "expect_positive": False,
        },
    ]

    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as mcp_b:
            await mcp_b.initialize()
            start_b, _, start_b_ms = await _call_tool(
                mcp_b,
                "start_memory_session",
                {"workspace_id": ws_alpha, "task_run_id": "task_b_cross_session_recall"},
            )
            assert start_b.get("session_id") == sid_alpha, f"Expected resumed session {sid_alpha}, got {start_b}"
            assert start_b.get("resumed") is True
            report["task_b_resumed"] = True
            report["start_task_b_ms"] = start_b_ms

            query_results = []
            positive_hits = 0
            positive_total = 0
            evidence_hits = 0
            latencies: list[float] = []

            if save_evidence_dir:
                save_evidence_dir.mkdir(parents=True, exist_ok=True)

            for q in queries:
                res, _, q_ms = await _call_tool(
                    mcp_b,
                    "search_screen_memory",
                    {"query": q["query"], "max_evidence": 5},
                )
                latencies.append(q_ms)
                combined_text = (res.get("answer") or "") + " " + " ".join(
                    str(s.get("text") or "") for s in (res.get("snippets") or [])
                )
                matched = any(tok.lower() in combined_text.lower() for tok in q["expected_any"])
                refs = res.get("evidence_refs") or []

                fetched_images = 0
                frame_latency_ms = None
                if refs and q["expect_positive"]:
                    f_meta, f_blocks, frame_latency_ms = await _call_tool(
                        mcp_b,
                        "get_evidence_frames",
                        {"evidence_refs": refs[:2], "include_image": True, "max_width": 960},
                    )
                    for b_idx, blk in enumerate(f_blocks):
                        if getattr(blk, "type", None) == "image" and getattr(blk, "data", None):
                            raw_img = base64.b64decode(blk.data)
                            Image.open(io.BytesIO(raw_img)).verify()
                            fetched_images += 1
                            if save_evidence_dir:
                                (save_evidence_dir / f"{q['id']}_frame_{b_idx}.jpg").write_bytes(raw_img)

                if q["expect_positive"]:
                    positive_total += 1
                    if matched:
                        positive_hits += 1
                    if fetched_images > 0:
                        evidence_hits += 1

                query_results.append(
                    {
                        "id": q["id"],
                        "query": q["query"],
                        "expect_positive": q["expect_positive"],
                        "found": res.get("found"),
                        "keyword_matched": matched if q["expect_positive"] else None,
                        "answer_preview": (res.get("answer") or "")[:240],
                        "latency_ms": q_ms,
                        "evidence_refs_count": len(refs),
                        "fetched_verified_images": fetched_images,
                        "frame_fetch_ms": frame_latency_ms,
                    }
                )

            recent, _, recent_ms = await _call_tool(mcp_b, "get_recent_events", {"limit": 10})
            routines, _, routines_ms = await _call_tool(mcp_b, "get_semantic_routines", {"limit": 10})

            report["task_b_queries"] = query_results
            report["recent_events_count"] = recent.get("count", 0)
            report["recent_events_ms"] = recent_ms
            report["semantic_routines"] = {
                "ready": routines.get("ready"),
                "count": routines.get("count", 0),
                "latency_ms": routines_ms,
                "sample": (routines.get("routines") or [])[:5],
            }
            report["summary"] = {
                "positive_recall": f"{positive_hits}/{positive_total}",
                "positive_recall_rate": round(positive_hits / max(1, positive_total), 3),
                "evidence_frame_hit_rate": round(evidence_hits / max(1, positive_total), 3),
                "query_latency_p50_ms": round(statistics.median(latencies), 2) if latencies else None,
                "query_latency_max_ms": round(max(latencies), 2) if latencies else None,
                "consolidation_ms": report["consolidation_ms"],
                "workspace_isolation_passed": report["workspace_isolation"]["passed"],
                "m_lt_ready": bool((report.get("post_task_a_status") or {}).get("m_lt_ready")),
            }

    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Generic MCP Client cross-task CUA trajectory replay benchmark.")
    parser.add_argument("--base-url", default=os.getenv("LIGHTMEM_BASE_URL", "http://127.0.0.1:8000"))
    parser.add_argument("--python", default=sys.executable, help="Python executable for spawning lightmem_mcp stdio server.")
    parser.add_argument("--model-id", default=os.getenv("LIGHTMEM_MODEL_ID"))
    parser.add_argument("--workspace-prefix", default="cua_replay")
    parser.add_argument("--skip-semantic", action="store_true")
    parser.add_argument("--skip-visual-embedding", action="store_true")
    parser.add_argument("--backend", default="auto", choices=["auto", "openai", "rule", "mock"])
    parser.add_argument("--generation-backend", default=None, choices=["llm", "rule"])
    parser.add_argument("--save-evidence-dir", default=None)
    parser.add_argument("--output-json", default=None)
    args = parser.parse_args()

    result = asyncio.run(
        run_replay_benchmark(
            base_url=args.base_url.rstrip("/"),
            python_exe=args.python,
            model_id=args.model_id,
            workspace_prefix=args.workspace_prefix,
            skip_semantic=args.skip_semantic,
            skip_visual_embedding=args.skip_visual_embedding,
            backend_mode=args.backend,
            generation_backend=args.generation_backend,
            save_evidence_dir=Path(args.save_evidence_dir) if args.save_evidence_dir else None,
        )
    )
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    print(rendered)
    if args.output_json:
        Path(args.output_json).write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
