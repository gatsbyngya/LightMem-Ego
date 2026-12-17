from __future__ import annotations

import asyncio
from typing import Any

from fastapi import APIRouter, Header, HTTPException, Request
from pydantic import BaseModel


class SearchMemoryBody(BaseModel):
    query: str
    tier: str | None = None
    limit: int = 8


class UpdateMemoryBody(BaseModel):
    content: str
    metadata: dict[str, Any] | None = None


class ConsolidateMemoryBody(BaseModel):
    seal_tail: bool = True
    backend: str = "auto"
    update_em2mem: bool = True
    skip_semantic: bool = False
    skip_visual_embedding: bool = False
    generation_backend: str | None = None
    force: bool = False
    mode: str = "sync"


def build_memories_router() -> APIRouter:
    router = APIRouter(prefix="/v2/sessions/{session_id}/memories", tags=["memories"])

    @router.get("")
    async def list_memories(session_id: str, request: Request, tier: str | None = None, limit: int = 100):
        container = request.app.state.platform
        try:
            items = await container.memory_service.list_memories(session_id, tier=tier, limit=limit)
            return {"status": "ok", "session_id": session_id, "count": len(items), "memories": items}
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except NotImplementedError as exc:
            raise HTTPException(status_code=501, detail=str(exc)) from exc

    @router.post("/search")
    async def search_memories(session_id: str, body: SearchMemoryBody, request: Request):
        container = request.app.state.platform
        try:
            items = await container.memory_service.search_memories(
                session_id, body.query, tier=body.tier, limit=body.limit
            )
            return {"status": "ok", "session_id": session_id, "count": len(items), "memories": items}
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except NotImplementedError as exc:
            raise HTTPException(status_code=501, detail=str(exc)) from exc

    @router.get("/status")
    async def memory_status(session_id: str, request: Request):
        container = request.app.state.platform
        harness = container.harness_service.get(session_id)
        if harness is not None and hasattr(harness, "memory_status"):
            return {"status": "ok", **(await harness.memory_status())}
        sess = container.session_store.get(session_id)
        session_dir = container.settings.media_root / session_id
        if sess is None and not session_dir.exists():
            raise HTTPException(status_code=404, detail=f"Session '{session_id}' not found.")
        from harnesses.em2mem_online.runtime import read_session_memory_status

        info = await asyncio.to_thread(
            read_session_memory_status,
            container.settings.media_root,
            session_id,
            active=harness is not None,
        )
        return {"status": "ok", **info}

    @router.post("/consolidate")
    async def consolidate(session_id: str, request: Request, body: ConsolidateMemoryBody | None = None):
        container = request.app.state.platform
        payload = body or ConsolidateMemoryBody()
        harness = container.harness_service.get(session_id)
        if harness is not None and hasattr(harness, "consolidate_memory"):
            result = await harness.consolidate_memory(
                seal_tail=payload.seal_tail,
                backend=payload.backend,
                update_em2mem=payload.update_em2mem,
                skip_semantic=payload.skip_semantic,
                skip_visual_embedding=payload.skip_visual_embedding,
                generation_backend=payload.generation_backend,
                force=payload.force,
                mode=payload.mode,
            )
            return {"status": "ok", "session_id": session_id, "consolidation": result}

        sess = container.session_store.get(session_id)
        session_dir = container.settings.media_root / session_id
        if sess is None and not session_dir.exists():
            raise HTTPException(status_code=404, detail=f"Session '{session_id}' not found.")
        if sess is not None and sess.get("harness_id") != "em2mem_online":
            raise HTTPException(status_code=501, detail="This harness does not support memory consolidation.")

        from harnesses.em2mem_online.memory.mst_to_em2mem import consolidate_short_term_to_em2mem
        from harnesses.em2mem_online.memory.short_term.frame_stream_event_builder import FrameStreamMicroEventBuilder
        from harnesses.em2mem_online.memory.short_term.mst_store import MSTStore
        from harnesses.em2mem_online.memory.short_term.refine_status import refresh_refine_windows
        from harnesses.em2mem_online.runtime import refine_pending_micro_events

        is_mock = bool(sess and (sess.get("frozen_config") or {}).get("model_provider") == "mock")
        resolved_backend = ("rule" if is_mock else "openai") if payload.backend == "auto" else payload.backend
        resolved_gen_backend = payload.generation_backend or ("rule" if is_mock else None)

        def _run_offline():
            FrameStreamMicroEventBuilder(session_dir).close_open_event(
                project_root=container.settings.media_root.parent,
                enqueue_refine=False,
                reason="manual_consolidate",
            )
            store = MSTStore(session_dir)
            refine_pending_micro_events(
                store,
                session_dir,
                backend="mock" if resolved_backend in {"rule", "mock"} else resolved_backend,
            )
            refresh_refine_windows(store, seal_tail=payload.seal_tail)
            return consolidate_short_term_to_em2mem(
                session_id=session_id,
                sessions_root=container.settings.media_root,
                backend=resolved_backend,
                update_em2mem=payload.update_em2mem,
                force=payload.force,
                skip_visual_embedding=payload.skip_visual_embedding,
                skip_semantic=payload.skip_semantic,
                generation_backend=resolved_gen_backend,
                seal_tail=payload.seal_tail,
            )

        result = await asyncio.to_thread(_run_offline)
        return {"status": "ok", "session_id": session_id, "consolidation": result}

    @router.get("/graph")
    async def graph(session_id: str, request: Request, scale: str = "30sec"):
        container = request.app.state.platform
        if container.harness_service.get(session_id) is not None:
            provider = container.memory_service.versioned(session_id)
            return await provider.memory_graph(scale)
        session_dir = container.settings.media_root / session_id
        if not session_dir.exists():
            raise HTTPException(status_code=404, detail="Session not found.")
        from contracts.errors import HarnessError
        from harnesses.em2mem_online.memory.view.graph_service import LongTermMemoryGraphService, MemoryGraphError

        service = LongTermMemoryGraphService(container.settings.media_root, session_id)
        try:
            return (await asyncio.to_thread(service.load, scale)).payload
        except MemoryGraphError as exc:
            raise HarnessError(exc.code, exc.status_code) from exc

    @router.put("/30sec")
    async def revise(session_id: str, request: Request, body: dict[str, Any], idempotency_key: str = Header()):
        provider = request.app.state.platform.memory_service.versioned(session_id)
        return await provider.revise_memory(body, idempotency_key, rollback=False)

    @router.post("/30sec/rollback")
    async def rollback(session_id: str, request: Request, body: dict[str, Any], idempotency_key: str = Header()):
        provider = request.app.state.platform.memory_service.versioned(session_id)
        return await provider.revise_memory(body, idempotency_key, rollback=True)

    @router.get("/{memory_id}")
    async def get_memory(session_id: str, memory_id: str, request: Request):
        try:
            item = await request.app.state.platform.memory_service.get_memory(session_id, memory_id)
        except KeyError as exc:
            raise HTTPException(404, str(exc)) from exc
        except NotImplementedError as exc:
            raise HTTPException(501, str(exc)) from exc
        if not item:
            raise HTTPException(404, "Memory not found.")
        return {"status": "ok", "memory": item}

    @router.put("/{memory_id}")
    async def update_memory(session_id: str, memory_id: str, body: UpdateMemoryBody, request: Request):
        container = request.app.state.platform
        try:
            updated = await container.memory_service.update_memory(
                session_id, memory_id, body.content, metadata=body.metadata
            )
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except NotImplementedError as exc:
            raise HTTPException(status_code=501, detail=str(exc)) from exc
        if not updated:
            raise HTTPException(status_code=404, detail=f"Memory '{memory_id}' not found.")
        return {"status": "ok", "memory": updated}

    @router.delete("/{memory_id}")
    async def delete_memory(session_id: str, memory_id: str, request: Request):
        container = request.app.state.platform
        try:
            deleted = await container.memory_service.delete_memory(session_id, memory_id)
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except NotImplementedError as exc:
            raise HTTPException(status_code=501, detail=str(exc)) from exc
        if not deleted:
            raise HTTPException(status_code=404, detail=f"Memory '{memory_id}' not found.")
        return {"status": "ok", "deleted": True, "memory_id": memory_id}

    return router
