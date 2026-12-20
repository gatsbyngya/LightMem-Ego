from __future__ import annotations

import asyncio
import os
from itertools import islice

from config_values import env_bool
from contracts.errors import HarnessError
from contracts.event import AgentEvent
from contracts.harness import IngestResult
from harnesses.events import RuntimeEvents

from .model_context import QueryModel
from .pipeline import OnlinePipeline
from .qa import ask
from .records import OnlineRecords


class EM2MemOnlineRuntime(RuntimeEvents):
    """One EM²Mem stream per platform session. Worker queues remain disk based."""

    def __init__(self, config):
        super().__init__(config["session_id"], "em2mem_online")
        self.pipeline = OnlinePipeline(config)
        self.records = OnlineRecords(self.pipeline)
        self.model = None if config["model_provider"] == "mock" else QueryModel(
            config["model_id"], config["api_key"], config["base_url"], config["model_provider"] == "qwen_vl")
        self.preloader = None
        self.running = False
        self.writing = asyncio.Lock()
        self.querying = asyncio.Lock()
        self.sequences = {}
        self.received = self.answered = 0

    async def start(self):
        await asyncio.to_thread(self.pipeline.start)
        hosted = os.getenv("EM2MEM_TEXT_EMBED_BACKEND", "").strip().lower() == "openai"
        if self.model is not None and hosted and env_bool("EM2MEM_STREAM_PRELOAD", True):
            from .query.snapshot_preload import SnapshotPreloader

            self.preloader = SnapshotPreloader(self.pipeline.directory, self.model).start()
        self.running = True
        await self.emit("stream.status", status="started", model_id=self.pipeline.model)

    async def stop(self):
        self.running = False
        async with self.querying, self.writing:
            try:
                await asyncio.to_thread(self.pipeline.stop)
            finally:
                try:
                    if self.preloader is not None:
                        await asyncio.to_thread(self.preloader.close)
                    if self.model is not None:
                        await self.model.close()
                finally:
                    await self.finish()

    async def ingest(self, obs):
        def ack(status, reason=""):
            return IngestResult(status == "accepted", status, self.session_id, obs.stream_id,
                                obs.sequence_id, reason=reason)
        if not self.running:
            return ack("rejected_closed")
        if self.writing.locked():
            return ack("backpressure", "Previous media write still in progress.")
        async with self.writing:
            key = obs.source_id, obs.stream_id, obs.modality
            if obs.sequence_id <= self.sequences.get(key, -1):
                return ack("outdated_dropped", "Duplicate or out-of-order sequence.")
            status = await asyncio.to_thread(self.pipeline.ingest, obs)
            if status == "accepted":
                self.sequences[key] = obs.sequence_id
                self.received += 1
                await self.emit("memory.updated", action="ingested", modality=obs.modality,
                                stream_id=obs.stream_id, sequence_id=obs.sequence_id)
            return ack(status)

    async def query(self, request):
        if not self.running or self.querying.locked():
            raise HarnessError("Session is closed or busy.", 409)
        async with self.querying:
            # A cancelled HTTP request cannot stop a running worker thread.
            # Keep the session lock until it stops using the cached client.
            loop = asyncio.get_running_loop()

            def publish(text, reset):
                # A slow consumer may miss previews. Preserve room for the
                # authoritative final answer and never block the model thread.
                if self.running and self._events.qsize() < self._events.maxsize - 1:
                    self._events.put_nowait(AgentEvent(self.session_id, "agent.response.delta",
                                                       {"text": text, "reset": reset}, source=self.source))

            def send_delta(text, reset):
                loop.call_soon_threadsafe(publish, text, reset)

            job = asyncio.create_task(asyncio.to_thread(
                ask, self.pipeline, self.records, self.model, request, send_delta))
            try:
                response = await asyncio.shield(job)
            except asyncio.CancelledError:
                await asyncio.gather(job, return_exceptions=True)
                raise
            await self.emit("agent.response", question=request.question, answer=response.answer,
                            model_used=response.model_used, latency_ms=response.latency_ms)
            self.answered += 1
            return response

    def runtime_snapshot(self):
        return {"session_id": self.session_id, "harness_id": self.source, "running": self.running,
                "model_id": self.pipeline.model, "observations_received": self.received,
                "queries_answered": self.answered, "input_mode": self.pipeline.mode,
                "m_cur_state": self.pipeline.current.get_state(), "m_st_state": self.pipeline.short.get_state()}

    def list_memories(self, *, tier=None, limit=100):
        return list(islice(self.records.records(tier, limit=limit), max(0, limit)))

    def search_memories(self, query, *, tier=None, limit=8):
        needle = query.casefold()
        return list(islice((m for m in self.records.records(tier) if needle in m.content.casefold()),
                           max(0, limit)))

    def get_memory(self, memory_id):
        return next((m for m in self.records.records() if m.memory_id == memory_id), None)

    async def edit(self, mid, content):
        async with self.querying, self.writing:
            record = await asyncio.to_thread(self.records.edit, mid, content)
            if record:
                await self.emit("memory.updated", action="deleted" if content is None else "updated", memory_id=mid)
            return record

    async def consolidate(
        self,
        *,
        seal_tail: bool = True,
        backend: str = "auto",
        update_em2mem: bool = True,
        skip_semantic: bool = False,
        skip_visual_embedding: bool = False,
        generation_backend: str | None = None,
        force: bool = False,
        mode: str = "sync",
    ) -> dict:
        from harnesses.em2mem_online.memory.short_term.frame_stream_event_builder import FrameStreamMicroEventBuilder
        from harnesses.em2mem_online.memory.short_term.refine_status import refresh_refine_windows
        from harnesses.em2mem_online.memory.mst_to_em2mem import consolidate_short_term_to_em2mem
        from harnesses.em2mem_online.preprocess.task_queue import enqueue_mst_consolidation_task

        resolved_backend = backend
        resolved_gen_backend = generation_backend
        if resolved_backend == "auto":
            resolved_backend = "rule" if self.model is None else "openai"
        if resolved_gen_backend is None and self.model is None:
            resolved_gen_backend = "rule"

        def _run_consolidation() -> dict:
            if self.pipeline.mode == "frame_audio_stream":
                FrameStreamMicroEventBuilder(self.pipeline.directory).close_open_event(
                    project_root=self.pipeline.project,
                    enqueue_refine=False,
                    reason="manual_consolidate",
                )
            if mode == "sync":
                refine_pending_micro_events(
                    self.pipeline.short,
                    self.pipeline.directory,
                    backend="mock" if resolved_backend in {"rule", "mock"} else resolved_backend,
                    model=self.pipeline.model if self.model is not None else None,
                )
            refresh_refine_windows(self.pipeline.short, seal_tail=seal_tail)
            if mode == "async":
                task_path = enqueue_mst_consolidation_task(
                    project_root=self.pipeline.project,
                    session_id=self.session_id,
                    backend=resolved_backend,
                    update_em2mem=update_em2mem,
                    force=force,
                    skip_visual_embedding=skip_visual_embedding,
                    skip_semantic=skip_semantic,
                )
                return {
                    "status": "queued",
                    "session_id": self.session_id,
                    "mode": "async",
                    "task_path": str(task_path) if task_path else None,
                }
            return consolidate_short_term_to_em2mem(
                session_id=self.session_id,
                sessions_root=self.pipeline.directory.parent,
                backend=resolved_backend,
                update_em2mem=update_em2mem,
                force=force,
                skip_visual_embedding=skip_visual_embedding,
                skip_semantic=skip_semantic,
                model_name=self.pipeline.model if self.model is not None else None,
                generation_backend=resolved_gen_backend,
                seal_tail=seal_tail,
            )

        async with self.querying, self.writing:
            result = await asyncio.to_thread(_run_consolidation)
            if mode == "sync" and result.get("updated_em2mem"):
                await self.emit("memory.updated", action="consolidated", tier="M_lt")
            return result

    def memory_status(self) -> dict:
        return read_session_memory_status(
            self.pipeline.directory.parent,
            self.session_id,
            active=self.running,
        )


def refine_pending_micro_events(store, session_dir, *, backend: str = "mock", model: str | None = None) -> int:
    """Inline-refine provisional frame-stream micro-events before sync M_st -> M_lt consolidation."""
    from harnesses.em2mem_online.memory.short_term.micro_event_refiner import MicroEventRefiner

    events = store.load_archive_events()
    pending = [
        event
        for event in events
        if event.get("status") not in {"refined", "final"}
        or event.get("needs_refine")
        or event.get("refined_stale")
    ]
    if not pending:
        return 0
    refiner = MicroEventRefiner(backend=backend, model=model)
    updates = [refiner.refine_event(event, session_dir, task_reason="sync_consolidate") for event in pending]
    store.update_events(updates)
    return len(updates)


def read_session_memory_status(sessions_root, session_id: str, *, active: bool = False) -> dict:
    from pathlib import Path
    from harnesses.em2mem_online.preprocess.io_utils import read_json
    from harnesses.em2mem_online.memory.current.mcur_store import MCurStore
    from harnesses.em2mem_online.memory.short_term.mst_store import MSTStore
    from harnesses.em2mem_online.memory.short_term.consolidation_state import load_consolidation_state

    session_dir = Path(sessions_root) / session_id
    if not session_dir.exists():
        return {
            "session_id": session_id,
            "exists": False,
            "active": active,
            "stage": "not_found",
            "m_cur_frames": 0,
            "m_st_events": 0,
            "m_st_archive_events": 0,
            "refined_events": 0,
            "pending_refine_events": 0,
            "ready_30s_windows": 0,
            "m_lt_ready": False,
            "memory_version": None,
            "graph_version": None,
            "semantic_version": None,
            "episodic_count": 0,
            "semantic_facts_count": 0,
        }

    mcur_state = MCurStore(session_dir).get_state()
    mst_store = MSTStore(session_dir)
    mst_state = mst_store.get_state()
    archive_state = mst_store.get_archive_state()
    refine_state = read_json(session_dir / "short_term" / "refine" / "refine_state.json", default={})
    if not isinstance(refine_state, dict):
        refine_state = {}
    cons_state = load_consolidation_state(session_dir, session_id)
    mem_cfg = read_json(session_dir / "em2mem" / "memory_config.json", default={})
    if not isinstance(mem_cfg, dict):
        mem_cfg = {}
    comp_versions = read_json(session_dir / "em2mem" / "incremental" / "component_versions.json", default={})
    if not isinstance(comp_versions, dict):
        comp_versions = {}
    status_json = read_json(session_dir / "status.json", default={})
    if not isinstance(status_json, dict):
        status_json = {}

    captions = read_json(session_dir / "em2mem" / "caption_root" / f"{session_id}_30sec.json", default=[])
    episodic_count = len(captions) if isinstance(captions, list) else 0
    semantic_dir = session_dir / "em2mem" / "semantic_root"
    semantic_payload: dict = {}
    if semantic_dir.is_dir():
        candidates = sorted(semantic_dir.glob("semantic_memory_*.json")) + [semantic_dir / f"{session_id}_semantic.json"]
        for cand in candidates:
            if cand.is_file():
                loaded = read_json(cand, default={})
                if isinstance(loaded, dict) and isinstance(loaded.get("facts"), list):
                    semantic_payload = loaded
                    break
    semantic_facts_count = len(semantic_payload.get("facts") or []) if isinstance(semantic_payload.get("facts"), list) else 0

    memory_version = (
        comp_versions.get("episodic")
        or mem_cfg.get("latest_ready_memory_version")
        or mem_cfg.get("memory_version")
        or mem_cfg.get("latest_fast_ready_version")
    )
    graph_version = comp_versions.get("graph") or mem_cfg.get("graph_version")
    semantic_version = comp_versions.get("semantic") or mem_cfg.get("semantic_version")
    m_lt_ready = bool(
        episodic_count > 0
        or mem_cfg.get("status") == "memory_ready"
        or mem_cfg.get("episodic_index_ready")
        or mem_cfg.get("long_term_partial_ready")
        or memory_version
    )

    return {
        "session_id": session_id,
        "exists": True,
        "active": active,
        "stage": status_json.get("stage") or ("memory_ready" if m_lt_ready else "stream_active" if active else "idle"),
        "m_cur_frames": int(mcur_state.get("frame_count", 0) or 0),
        "m_cur_transcripts": int(mcur_state.get("transcript_segment_count", 0) or 0),
        "m_st_events": int(mst_state.get("event_count", 0) or 0),
        "m_st_archive_events": int(archive_state.get("event_count", mst_state.get("event_count", 0)) or 0),
        "refined_events": int(refine_state.get("refined_event_count", archive_state.get("refined_event_count", 0)) or 0),
        "pending_refine_events": int(refine_state.get("pending_event_count", archive_state.get("unrefined_event_count", 0)) or 0),
        "ready_30s_windows": int(refine_state.get("ready_30s_window_count", 0) or 0),
        "consolidated_windows": len(cons_state.get("window_to_episode") or {}),
        "pending_memory_handoffs": len(cons_state.get("pending_memory_handoffs") or {}),
        "m_lt_ready": m_lt_ready,
        "memory_version": memory_version,
        "graph_version": graph_version,
        "semantic_version": semantic_version,
        "episodic_count": episodic_count,
        "semantic_facts_count": semantic_facts_count,
        "last_error": status_json.get("error"),
    }
