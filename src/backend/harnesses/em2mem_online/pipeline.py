"""Disk protocol and worker scheduling shared with the legacy streaming endpoints."""
import hashlib
import math
import os
import time
from pathlib import Path
from uuid import uuid4

from config_values import env_bool
from contracts.errors import HarnessError
from harnesses.em2mem_online.memory.current.mcur_store import MCurStore
from harnesses.em2mem_online.streaming.pipeline.audio_stream import AudioStreamStore
from harnesses.em2mem_online.streaming.pipeline.frame_stream import FrameStreamStore
from harnesses.em2mem_online.streaming.pipeline.realtime_ingest import ingest_audio_chunk, ingest_frame
from harnesses.em2mem_online.preprocess.io_utils import read_json, utc_now_iso, write_json_atomic, write_status
from harnesses.em2mem_online.memory.short_term.frame_stream_event_builder import FrameStreamMicroEventBuilder
from harnesses.em2mem_online.memory.short_term.mst_store import MSTStore
from harnesses.em2mem_online.memory.short_term.stream_chunk_manager import StreamChunkManager, probe_duration


class OnlinePipeline:
    def __init__(self, config, *, on_events=None):
        self.on_events = on_events
        if on_events and env_bool("EM2MEM_FRAME_STREAM_ENQUEUE_REFINE", True):
            raise ValueError("Inline event processing requires the disk refine queue to be disabled")
        self.sid = config["session_id"]
        self.resume = bool(config.get("resume", False))
        root = Path(config["sessions_root"]).resolve()
        self.directory = root / self.sid
        self.project = root.parent
        self.mode = "chunk" if config.get("transport_id") == "video_chunks" else "frame_audio_stream"
        self.manager = StreamChunkManager(self.directory)
        self.current = MCurStore(self.directory)
        self.short = MSTStore(self.directory)
        self.model = config["model_id"]
        self.origins = {}
        self.last_index = {"image": -1, "audio": -1}
        self.timeline_offset_s = 0.0

    def _compute_resume_offset_seconds(self) -> float:
        max_end = 0.0
        for event in self.short.load_archive_events():
            try:
                max_end = max(max_end, float(event.get("end_time", 0.0) or 0.0))
            except (TypeError, ValueError):
                pass
        st_state = self.short.get_state()
        try:
            max_end = max(max_end, float(st_state.get("last_processed_time", 0.0) or 0.0))
        except (TypeError, ValueError):
            pass
        for frame in self.current.load_frames():
            try:
                max_end = max(max_end, float(frame.get("timestamp", 0.0) or 0.0))
            except (TypeError, ValueError):
                pass
        if max_end <= 0.0:
            return 0.0
        # Advance to the next clean 30-second episodic window boundary so
        # resumed tasks never overlap already-consolidated windows.
        return float(math.ceil((max_end + 0.001) / 30.0) * 30.0)

    def start(self):
        resuming = self.resume and self.directory.exists()
        self.directory.mkdir(parents=True, exist_ok=resuming)
        meta = {"harness_id": "em2mem_online", "model_id": self.model, "input_mode": self.mode}
        metadata_path = self.directory / "metadata.json"
        if resuming and metadata_path.is_file():
            existing_meta = read_json(metadata_path, default={})
            if not isinstance(existing_meta, dict):
                existing_meta = {}
            existing_meta.update({
                "session_id": self.sid,
                "resumed_at": utc_now_iso(),
                "model_id": self.model,
                "input_mode": self.mode,
            })
            write_json_atomic(metadata_path, existing_meta)
        else:
            write_json_atomic(metadata_path, {
                "session_id": self.sid, "source": "stream", "upload_time": utc_now_iso(),
                "saved_video_path": str(self.directory / "input.mp4"), "metadata": meta, **meta,
            })
        state = self.manager.init_stream(
            chunk_duration=float(os.getenv("EM2MEM_STREAM_PROCESSING_CHUNK_SECONDS") or 5), metadata=meta)
        state["input_mode"] = self.mode
        if self.mode == "frame_audio_stream":
            for key, store, mod_key, idx_field in (
                ("frame_stream", FrameStreamStore, "image", "latest_frame_index"),
                ("audio_stream", AudioStreamStore, "audio", "latest_audio_index"),
            ):
                stream = store(self.directory)
                stream_state = stream.initialize(stream_id=state["stream_id"], input_mode=self.mode)
                state[key] = stream.public_status(input_mode=self.mode)
                if resuming and isinstance(stream_state, dict):
                    raw_idx = stream_state.get(idx_field)
                    if raw_idx is None and mod_key == "audio":
                        raw_idx = stream_state.get("latest_chunk_index")
                    if raw_idx is not None:
                        try:
                            self.last_index[mod_key] = max(self.last_index[mod_key], int(raw_idx))
                        except (TypeError, ValueError):
                            pass
        self.manager.save_stream_state(state)
        self.timeline_offset_s = self._compute_resume_offset_seconds() if resuming else 0.0
        write_status(session_dir=self.directory, session_id=self.sid, status="streaming",
                     stage="stream_active", progress=0, error=None)
        self.started = time.monotonic_ns()

    def stop(self):
        self.manager.mark_stream_ending(final_chunk_index=None, close_open_event=True)
        if self.mode == "frame_audio_stream" and env_bool("EM2MEM_FRAME_STREAM_ENABLE_MST", True):
            closed = FrameStreamMicroEventBuilder(self.directory).close_open_event(
                project_root=self.project, enqueue_refine=env_bool("EM2MEM_FRAME_STREAM_ENQUEUE_REFINE", True),
                reason="stream_end")
            self._notify_events(closed)
        write_status(session_dir=self.directory, session_id=self.sid, status="streaming",
                     stage="stream_ending", progress=0, error=None)
        self.manager.enqueue_stream_end_if_ready(self.project)

    def _notify_events(self, result):
        if self.on_events and result and result.get("closed_event_ids"):
            self.on_events(self.short.archive_by_ids(result["closed_event_ids"]))

    def _video(self, obs):
        path = self.manager.tmp_dir / f"{uuid4().hex}.mp4"
        try:
            path.write_bytes(obs.payload_bytes)
            duration = probe_duration(path)
            result = self.manager.register_upload_chunk_transaction(
                tmp_upload_path=path, upload_chunk_index=obs.sequence_id,
                checksum=hashlib.sha256(obs.payload_bytes).hexdigest(),
                size_bytes=len(obs.payload_bytes), actual_duration=duration)
            if result.get("duplicate"):
                return "duplicate_ignored"
            self.manager.enqueue_ready_upload_chunk(self.project)
            return "accepted"
        except (ValueError, RuntimeError) as exc:
            raise HarnessError("Invalid or conflicting video chunk.", 422) from exc
        finally:
            path.unlink(missing_ok=True)

    def _safe_frame_ref(self, raw_ref: str | None) -> str | None:
        if not raw_ref:
            return None
        cleaned = str(raw_ref).strip().replace("\\", "/")
        if not cleaned or cleaned.startswith("/") or ".." in Path(cleaned).parts:
            return None
        candidate = (self.directory / cleaned).resolve()
        base = self.directory.resolve()
        if not candidate.is_relative_to(base) or not candidate.is_file():
            return None
        if candidate.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            return None
        return candidate.relative_to(base).as_posix()

    def _note(self, obs, text, seconds, frame_path=None):
        # Explicit text and producer annotations are separate from automatically segmented video.
        event_id = "note_" + uuid4().hex
        resolved_frame = frame_path or self._safe_frame_ref((obs.metadata or {}).get("frame_ref"))
        frames = [{"timestamp": seconds, "path": resolved_frame}] if resolved_frame else []
        end_seconds = round(float(seconds) + 0.25, 3)
        event_payload = {
            "event_id": event_id, "start_time": seconds, "end_time": end_seconds,
            "event_caption_refined": text, "status": "refined", "keyframes": frames,
            "source": obs.source_id, "stream_id": obs.stream_id, "annotation": True,
        }
        meta = obs.metadata or {}
        if meta.get("task_run_id"):
            event_payload["task_run_id"] = str(meta["task_run_id"])
        if isinstance(meta.get("cua_observation"), dict):
            cua = dict(meta["cua_observation"])
            event_payload["cua_observation"] = cua
            action = cua.get("action")
            if isinstance(action, dict):
                action_text = " ".join(
                    str(v) for v in (action.get("type"), action.get("target"), action.get("value")) if v
                ).strip()
                if action_text:
                    event_payload["main_actions"] = [action_text]
            elif isinstance(action, str) and action.strip():
                event_payload["main_actions"] = [action.strip()]
            if cua.get("app"):
                event_payload["entities"] = [str(cua["app"]).strip()]
        self.short.append_events([event_payload])
        if not resolved_frame:
            self.current.update_from_chunk(
                {"start_time": seconds, "end_time": end_seconds}, [],
                [{"start": seconds, "end": end_seconds, "text": text, "note_id": event_id, "segment_id": event_id}])
        if isinstance(obs.metadata, dict):
            obs.metadata["_event_id"] = event_id
            obs.metadata["_timeline_seconds"] = seconds
            if resolved_frame:
                obs.metadata["_frame_ref"] = resolved_frame

    def ingest(self, obs):
        if obs.modality == "video":
            return self._video(obs)
        elapsed = time.monotonic_ns() - self.started
        origin = self.origins.setdefault((obs.source_id, obs.clock_id), obs.source_timestamp_ns - elapsed)
        ms = int(round(self.timeline_offset_s * 1000)) + max(0, (obs.source_timestamp_ns - origin) // 1_000_000)
        if obs.modality == "text":
            self._note(obs, obs.payload_text.strip(), ms / 1000)
            return "accepted"
        index = self.last_index[obs.modality] + 1
        common = dict(sessions_root=self.directory.parent, relative_ts_ms=ms, source=obs.source_id,
                      source_ts_ms=obs.source_timestamp_ns // 1_000_000,
                      timestamp_source=obs.clock_id, format=obs.encoding)
        if obs.modality == "image":
            result = ingest_frame(self.project, self.sid, obs.payload_bytes, frame_index=index, **common)
        else:
            result = ingest_audio_chunk(self.project, self.sid, obs.payload_bytes, audio_index=index,
                                        duration_ms=obs.duration_ns // 1_000_000 if obs.duration_ns else None,
                                        enqueue_asr=True, **common)
        status = result.get("status")
        if result.get("_http_status_code", 200) >= 400:
            raise HarnessError("EM²Mem rejected the media input. Check encoding and size.", 422)
        if status not in {"frame_received", "audio_chunk_received"}:
            return status
        self.last_index[obs.modality] = index
        obs.payload_ref = result.get("saved_path") or ""
        if result.get("mcur_error") or result.get("frame_mst_error") or (result.get("asr_enqueue") or {}).get("error"):
            raise HarnessError("Media saved, but a memory update failed.", 503)
        self._notify_events(result.get("frame_mst"))
        if obs.modality == "image" and obs.metadata.get("caption"):
            self._note(obs, str(obs.metadata["caption"]), ms / 1000, obs.payload_ref)
        return "accepted"
