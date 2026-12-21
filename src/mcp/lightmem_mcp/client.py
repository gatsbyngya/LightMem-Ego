from __future__ import annotations

from dataclasses import dataclass
import time
from typing import Any
from urllib.parse import quote
import uuid

import httpx

from .config import LightMemMCPConfig
from .evidence import EvidenceRegistry, downscale_image_bytes, truncate_text


HABIT_STRENGTH_RANK = {
    "strong": 4,
    "high": 4,
    "medium": 3,
    "moderate": 3,
    "weak": 2,
    "low": 2,
    "emerging": 1,
}


class LightMemBackendError(RuntimeError):
    def __init__(self, code: str, message: str, *, status_code: int | None = None, details: Any = None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.status_code = status_code
        self.details = details

    def to_dict(self) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "status": "error",
            "error_code": self.code,
            "message": self.message,
        }
        if self.status_code is not None:
            payload["http_status"] = self.status_code
        if self.details is not None:
            payload["details"] = self.details
        return payload


@dataclass
class FetchedEvidenceFrame:
    evidence_ref: str
    session_id: str
    path: str
    file_url: str
    available: bool
    timestamp_seconds: float | None = None
    source_event_id: str | None = None
    image_bytes: bytes | None = None
    image_format: str | None = None
    dimensions: tuple[int, int] | None = None
    error: str | None = None

    def to_metadata(self) -> dict[str, Any]:
        meta: dict[str, Any] = {
            "evidence_ref": self.evidence_ref,
            "session_id": self.session_id,
            "path": self.path,
            "file_url": self.file_url,
            "available": self.available,
        }
        if self.timestamp_seconds is not None:
            meta["timestamp_seconds"] = self.timestamp_seconds
        if self.source_event_id:
            meta["source_event_id"] = self.source_event_id
        if self.dimensions:
            meta["width"], meta["height"] = self.dimensions
        if self.error:
            meta["error"] = self.error
        return meta


class LightMemBackendClient:
    """Thin async HTTP client adapting LightMem-Omni Platform v2 APIs for MCP tools."""

    def __init__(
        self,
        config: LightMemMCPConfig | None = None,
        *,
        http_client: httpx.AsyncClient | None = None,
        evidence_registry: EvidenceRegistry | None = None,
    ) -> None:
        self.config = config or LightMemMCPConfig.from_env()
        self._external_client = http_client is not None
        self._client = http_client
        self.evidence = evidence_registry or EvidenceRegistry()
        self.bound_session_id: str | None = self.config.pinned_session_id
        self.bound_workspace_id: str | None = self.config.default_workspace_id
        self.active_task_run_id: str | None = None

    def _headers(self) -> dict[str, str]:
        headers = {"Accept": "application/json"}
        if self.config.api_token:
            headers["Authorization"] = f"Bearer {self.config.api_token}"
            headers["X-Em2Mem-Admin-Token"] = self.config.api_token
        return headers

    def _get_client(self) -> httpx.AsyncClient:
        if self._client is None:
            is_local = any(
                self.config.base_url.startswith(prefix)
                for prefix in ("http://127.0.0.1", "http://localhost", "http://[::1]", "https://127.0.0.1", "https://localhost")
            )
            self._client = httpx.AsyncClient(
                base_url=self.config.base_url,
                headers=self._headers(),
                timeout=self.config.request_timeout_s,
                trust_env=not is_local,
            )
        return self._client

    async def aclose(self) -> None:
        if self._client is not None and not self._external_client:
            await self._client.aclose()
            self._client = None

    async def _request(
        self,
        method: str,
        path: str,
        *,
        json_body: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        timeout: float | None = None,
    ) -> httpx.Response:
        client = self._get_client()
        try:
            return await client.request(
                method,
                path,
                json=json_body,
                params=params,
                headers=self._headers(),
                timeout=timeout or self.config.request_timeout_s,
            )
        except httpx.TimeoutException as exc:
            raise LightMemBackendError(
                "backend_timeout",
                f"LightMem-Omni backend timed out calling {method} {path}.",
            ) from exc
        except httpx.HTTPError as exc:
            raise LightMemBackendError(
                "backend_unreachable",
                f"Could not reach LightMem-Omni backend at {self.config.base_url}: {exc}",
            ) from exc

    async def _resolve_session_id(
        self,
        session_id: str | None = None,
        *,
        workspace_id: str | None = None,
    ) -> str:
        requested = (session_id or "").strip() or None
        if self.config.strict_session_pin and self.config.pinned_session_id:
            if requested and requested != self.config.pinned_session_id:
                raise LightMemBackendError(
                    "session_scope_violation",
                    f"Session is pinned to '{self.config.pinned_session_id}'; access to '{requested}' is denied.",
                )
            return self.config.pinned_session_id

        if requested:
            return requested

        ws = (workspace_id or "").strip() or None
        if ws and ws != self.bound_workspace_id:
            resp = await self._request("GET", f"/v2/sessions/by-workspace/{quote(ws, safe='')}")
            if resp.status_code == 200:
                sid = str((resp.json().get("session") or {}).get("session_id") or "").strip()
                if sid:
                    return sid
            raise LightMemBackendError(
                "workspace_not_found",
                f"Workspace '{ws}' has no memory session yet. Call start_memory_session first.",
                status_code=resp.status_code,
            )

        if self.bound_session_id:
            return self.bound_session_id

        if self.config.default_workspace_id:
            resp = await self._request(
                "GET",
                f"/v2/sessions/by-workspace/{quote(self.config.default_workspace_id, safe='')}",
            )
            if resp.status_code == 200:
                sid = str((resp.json().get("session") or {}).get("session_id") or "").strip()
                if sid:
                    self.bound_session_id = sid
                    return sid

        raise LightMemBackendError(
            "no_active_session",
            "No memory session is bound. Call start_memory_session first or pass session_id.",
        )

    def _safe_json(self, resp: httpx.Response) -> dict[str, Any]:
        try:
            data = resp.json()
            return data if isinstance(data, dict) else {"data": data}
        except Exception:
            return {"raw_text": resp.text[:500]}

    # ------------------------------------------------------------------
    # Group A: Lifecycle & Write Tools
    # ------------------------------------------------------------------

    async def start_memory_session(
        self,
        *,
        workspace_id: str | None = None,
        task_goal: str | None = None,
        task_run_id: str | None = None,
        harness_id: str | None = None,
        model_id: str | None = None,
        title: str | None = None,
    ) -> dict[str, Any]:
        ws = (workspace_id or self.config.default_workspace_id or "").strip() or None
        if self.config.strict_session_pin and self.config.pinned_session_id:
            resp = await self._request("POST", f"/v2/sessions/{quote(self.config.pinned_session_id, safe='')}/resume", json_body={})
            if resp.status_code >= 400:
                raise LightMemBackendError(
                    "session_resume_failed",
                    f"Failed to resume pinned session '{self.config.pinned_session_id}'.",
                    status_code=resp.status_code,
                    details=self._safe_json(resp),
                )
            session = resp.json().get("session") or {}
        else:
            body: dict[str, Any] = {
                "harness_id": (harness_id or self.config.default_harness_id).strip(),
                "transport_id": self.config.default_transport_id,
            }
            if ws:
                body["workspace_id"] = ws
            resolved_model = (model_id or self.config.default_model_id or "").strip()
            if resolved_model:
                body["model_id"] = resolved_model
            if title:
                body["title"] = title.strip()
            elif ws:
                body["title"] = f"CUA Workspace · {ws}"

            resp = await self._request("POST", "/v2/sessions", json_body=body)
            if resp.status_code >= 400:
                raise LightMemBackendError(
                    "session_start_failed",
                    f"Failed to start or resume memory session (HTTP {resp.status_code}).",
                    status_code=resp.status_code,
                    details=self._safe_json(resp),
                )
            session = resp.json().get("session") or {}

        sid = str(session.get("session_id") or "")
        run_id = (task_run_id or "").strip() or f"task_{uuid.uuid4().hex[:8]}"
        self.bound_session_id = sid
        self.bound_workspace_id = session.get("workspace_id") or ws
        self.active_task_run_id = run_id

        # Record task start goal as an explicit lightweight anchor if provided
        if task_goal and task_goal.strip():
            await self._request(
                "POST",
                f"/v2/sessions/{quote(sid, safe='')}/cua/observations",
                json_body={
                    "task_run_id": run_id,
                    "kind": "user_instruction",
                    "instruction": task_goal.strip(),
                    "source_id": "cua_mcp",
                },
            )

        status_resp = await self._request("GET", f"/v2/sessions/{quote(sid, safe='')}/memories/status")
        mem_status = self._safe_json(status_resp) if status_resp.status_code == 200 else {}

        return {
            "status": "ok",
            "session_id": sid,
            "workspace_id": session.get("workspace_id") or ws,
            "task_run_id": run_id,
            "resumed": bool(session.get("resumed", False)),
            "harness_id": session.get("harness_id"),
            "model_id": session.get("model_id"),
            "frame_upload_url": f"{self.config.base_url}/v2/sessions/{sid}/frames",
            "memory_summary": {
                "m_cur_frames": mem_status.get("m_cur_frames", 0),
                "m_st_events": mem_status.get("m_st_events", 0),
                "m_lt_ready": bool(mem_status.get("m_lt_ready", False)),
                "episodic_count": mem_status.get("episodic_count", 0),
                "semantic_facts_count": mem_status.get("semantic_facts_count", 0),
            },
        }

    async def record_observation(
        self,
        *,
        session_id: str | None = None,
        workspace_id: str | None = None,
        task_run_id: str | None = None,
        kind: str = "agent_action",
        app: str | None = None,
        url: str | None = None,
        instruction: str | None = None,
        action: dict[str, Any] | str | None = None,
        result: str | None = None,
        summary: str | None = None,
        timestamp_ms: int | None = None,
        screenshot_ref: str | None = None,
        screenshot_base64: str | None = None,
        screenshot_encoding: str = "jpeg",
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        sid = await self._resolve_session_id(session_id, workspace_id=workspace_id)
        run_id = (task_run_id or self.active_task_run_id or "").strip() or None
        body: dict[str, Any] = {
            "kind": kind,
            "source_id": "cua_mcp",
            "metadata": dict(metadata or {}),
        }
        if run_id:
            body["task_run_id"] = run_id
        if app:
            body["app"] = app
        if url:
            body["url"] = url
        if instruction:
            body["instruction"] = instruction
        if action is not None:
            body["action"] = action
        if result:
            body["result"] = result
        if summary:
            body["summary"] = summary
        if timestamp_ms is not None:
            body["source_timestamp_ns"] = int(timestamp_ms) * 1_000_000
        if screenshot_ref:
            body["screenshot_ref"] = screenshot_ref
        if screenshot_base64:
            body["screenshot_base64"] = screenshot_base64
            body["screenshot_encoding"] = screenshot_encoding

        resp = await self._request("POST", f"/v2/sessions/{quote(sid, safe='')}/cua/observations", json_body=body)
        if resp.status_code == 404:
            # Auto-resume stopped persistent session once and retry write.
            resume_resp = await self._request("POST", f"/v2/sessions/{quote(sid, safe='')}/resume", json_body={})
            if resume_resp.status_code == 200:
                resp = await self._request(
                    "POST",
                    f"/v2/sessions/{quote(sid, safe='')}/cua/observations",
                    json_body=body,
                )
        if resp.status_code >= 400:
            raise LightMemBackendError(
                "record_observation_failed",
                f"Failed to record observation (HTTP {resp.status_code}).",
                status_code=resp.status_code,
                details=self._safe_json(resp),
            )
        data = self._safe_json(resp)
        ev_ref = self.evidence.mint(
            session_id=sid,
            raw_path=data.get("frame_ref"),
            timestamp_seconds=data.get("timeline_seconds"),
            source_event_id=data.get("event_id"),
        )
        return {
            "status": "ok",
            "session_id": sid,
            "task_run_id": run_id,
            "accepted": bool((data.get("ack") or {}).get("accepted", True)),
            "event_id": data.get("event_id"),
            "timeline_seconds": data.get("timeline_seconds"),
            "evidence_ref": ev_ref,
        }

    async def finish_memory_session(
        self,
        *,
        session_id: str | None = None,
        workspace_id: str | None = None,
        consolidate: bool = True,
        wait: bool = True,
        stop_session: bool = False,
        skip_semantic: bool = False,
        skip_visual_embedding: bool = False,
        backend: str = "auto",
        generation_backend: str | None = None,
    ) -> dict[str, Any]:
        sid = await self._resolve_session_id(session_id, workspace_id=workspace_id)
        t0 = time.perf_counter()
        consolidation: dict[str, Any] | None = None
        if consolidate:
            body: dict[str, Any] = {
                "seal_tail": True,
                "backend": backend,
                "update_em2mem": True,
                "skip_semantic": skip_semantic,
                "skip_visual_embedding": skip_visual_embedding,
                "mode": "sync" if wait else "async",
            }
            if generation_backend:
                body["generation_backend"] = generation_backend
            resp = await self._request(
                "POST",
                f"/v2/sessions/{quote(sid, safe='')}/memories/consolidate",
                json_body=body,
                timeout=self.config.consolidate_timeout_s,
            )
            if resp.status_code >= 400:
                raise LightMemBackendError(
                    "consolidation_failed",
                    f"Memory consolidation failed (HTTP {resp.status_code}).",
                    status_code=resp.status_code,
                    details=self._safe_json(resp),
                )
            consolidation = self._safe_json(resp).get("consolidation")

        stopped = False
        if stop_session:
            stop_resp = await self._request("POST", f"/v2/sessions/{quote(sid, safe='')}/stop")
            stopped = stop_resp.status_code == 200

        build_status = await self.get_memory_build_status(session_id=sid)
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        return {
            "status": "ok",
            "session_id": sid,
            "task_run_id": self.active_task_run_id,
            "consolidated": consolidate,
            "stopped": stopped,
            "elapsed_ms": elapsed_ms,
            "consolidation": consolidation,
            "memory_status": build_status,
        }

    async def get_memory_build_status(
        self,
        *,
        session_id: str | None = None,
        workspace_id: str | None = None,
    ) -> dict[str, Any]:
        sid = await self._resolve_session_id(session_id, workspace_id=workspace_id)
        resp = await self._request("GET", f"/v2/sessions/{quote(sid, safe='')}/memories/status")
        if resp.status_code == 404:
            return {
                "status": "not_found",
                "session_id": sid,
                "exists": False,
                "m_lt_ready": False,
            }
        if resp.status_code >= 400:
            raise LightMemBackendError(
                "status_failed",
                f"Failed to query memory build status (HTTP {resp.status_code}).",
                status_code=resp.status_code,
                details=self._safe_json(resp),
            )
        return self._safe_json(resp)

    # ------------------------------------------------------------------
    # Group B: Read & Evidence Tools
    # ------------------------------------------------------------------

    async def search_screen_memory(
        self,
        *,
        query: str,
        session_id: str | None = None,
        workspace_id: str | None = None,
        mode: str = "auto",
        max_evidence: int = 5,
    ) -> dict[str, Any]:
        clean_query = (query or "").strip()
        if not clean_query:
            raise LightMemBackendError("invalid_query", "query must be a non-empty string.")
        sid = await self._resolve_session_id(session_id, workspace_id=workspace_id)
        capped_k = max(1, min(12, int(max_evidence)))
        body = {
            "question": clean_query,
            "mode": mode,
            "include_evidence": True,
            "max_evidence": capped_k,
        }
        t0 = time.perf_counter()
        resp = await self._request(
            "POST",
            f"/v2/sessions/{quote(sid, safe='')}/query",
            json_body=body,
            timeout=self.config.query_timeout_s,
        )
        if resp.status_code in (404, 409):
            # Resume stopped session transparently so cross-task/post-stop recall always works.
            resume_resp = await self._request("POST", f"/v2/sessions/{quote(sid, safe='')}/resume", json_body={})
            if resume_resp.status_code == 200:
                resp = await self._request(
                    "POST",
                    f"/v2/sessions/{quote(sid, safe='')}/query",
                    json_body=body,
                    timeout=self.config.query_timeout_s,
                )
        if resp.status_code >= 400:
            raise LightMemBackendError(
                "memory_query_failed",
                f"Screen memory search failed (HTTP {resp.status_code}).",
                status_code=resp.status_code,
                details=self._safe_json(resp),
            )

        data = self._safe_json(resp)
        raw_evidence = data.get("evidence") or []
        raw_frames = (data.get("metadata") or {}).get("evidence_frames") or []

        snippets: list[dict[str, Any]] = []
        evidence_refs: list[str] = []
        seen_refs: set[str] = set()

        def _add_ref(raw_path: str | None, ts: float | None = None, event_id: str | None = None) -> str | None:
            ref = self.evidence.mint(
                session_id=sid,
                raw_path=raw_path,
                timestamp_seconds=ts,
                source_event_id=event_id,
            )
            if ref and ref not in seen_refs and len(evidence_refs) < self.config.max_evidence_frames:
                seen_refs.add(ref)
                evidence_refs.append(ref)
            return ref

        for item in raw_evidence[:capped_k]:
            if not isinstance(item, dict):
                continue
            text = (
                item.get("content")
                or item.get("caption")
                or item.get("text")
                or item.get("summary")
                or ""
            )
            meta = item.get("metadata") if isinstance(item.get("metadata"), dict) else {}
            start_t = item.get("start_time") if item.get("start_time") is not None else meta.get("start_time")
            end_t = item.get("end_time") if item.get("end_time") is not None else meta.get("end_time")
            ev_id = str(item.get("memory_id") or item.get("event_id") or item.get("doc_id") or "") or None
            frame_ref = _add_ref(
                item.get("payload_ref") or item.get("path") or item.get("file_url"),
                ts=float(start_t) if isinstance(start_t, (int, float)) else None,
                event_id=ev_id,
            )
            for kf in (meta.get("keyframes") or item.get("keyframes") or []):
                if isinstance(kf, dict):
                    _add_ref(
                        kf.get("path") or kf.get("thumbnail_url"),
                        ts=kf.get("timestamp") if isinstance(kf.get("timestamp"), (int, float)) else kf.get("timestamp_seconds"),
                        event_id=ev_id,
                    )
            snippets.append(
                {
                    "id": ev_id,
                    "tier": item.get("tier") or item.get("source") or "memory",
                    "start_time": start_t,
                    "end_time": end_t,
                    "text": truncate_text(text, self.config.max_text_chars),
                    "evidence_ref": frame_ref,
                }
            )

        for frame in raw_frames:
            if isinstance(frame, dict):
                _add_ref(
                    frame.get("path") or frame.get("file_url") or frame.get("url"),
                    ts=frame.get("timestamp") if isinstance(frame.get("timestamp"), (int, float)) else frame.get("timestamp_seconds"),
                    event_id=str(frame.get("memory_id") or frame.get("event_id") or "") or None,
                )

        answer = truncate_text(data.get("answer") or "", self.config.max_text_chars * 3)
        no_obs = not snippets and (not answer or answer.lower() in {"no observations.", "no relevant memory found."})
        return {
            "status": "ok",
            "session_id": sid,
            "found": not no_obs,
            "answer": answer if not no_obs else "No matching screen memory found.",
            "retrieval_mode": (data.get("metadata") or {}).get("retrieval_mode") or mode,
            "latency_ms": round(float(data.get("latency_ms") or (time.perf_counter() - t0) * 1000.0), 2),
            "snippets": snippets,
            "evidence_available": bool(evidence_refs),
            "evidence_refs": evidence_refs,
            "evidence_note": (
                f"{len(evidence_refs)} verifiable frame reference(s) available via get_evidence_frames."
                if evidence_refs
                else "No verifiable screen frames attached to this answer; treat as text-only recollection."
            ),
        }

    async def get_recent_events(
        self,
        *,
        session_id: str | None = None,
        workspace_id: str | None = None,
        limit: int = 10,
        task_run_id: str | None = None,
        tier: str = "M_st",
    ) -> dict[str, Any]:
        sid = await self._resolve_session_id(session_id, workspace_id=workspace_id)
        capped_limit = max(1, min(50, int(limit)))
        fetch_limit = capped_limit * 3 if task_run_id else capped_limit
        resp = await self._request(
            "GET",
            f"/v2/sessions/{quote(sid, safe='')}/memories",
            params={"tier": tier, "limit": fetch_limit},
        )
        if resp.status_code == 404:
            resume_resp = await self._request("POST", f"/v2/sessions/{quote(sid, safe='')}/resume", json_body={})
            if resume_resp.status_code == 200:
                resp = await self._request(
                    "GET",
                    f"/v2/sessions/{quote(sid, safe='')}/memories",
                    params={"tier": tier, "limit": fetch_limit},
                )
        if resp.status_code >= 400:
            raise LightMemBackendError(
                "recent_events_failed",
                f"Failed to load recent events (HTTP {resp.status_code}).",
                status_code=resp.status_code,
                details=self._safe_json(resp),
            )

        raw_items = self._safe_json(resp).get("memories") or []
        events: list[dict[str, Any]] = []
        for item in raw_items:
            if not isinstance(item, dict):
                continue
            meta = item.get("metadata") if isinstance(item.get("metadata"), dict) else {}
            item_task = meta.get("task_run_id")
            if task_run_id and item_task != task_run_id:
                continue
            ev_id = str(item.get("memory_id") or "")
            refs: list[str] = []
            primary = self.evidence.mint(
                session_id=sid,
                raw_path=item.get("payload_ref"),
                timestamp_seconds=meta.get("start_time"),
                source_event_id=ev_id,
            )
            if primary:
                refs.append(primary)
            for kf in meta.get("keyframes") or []:
                if isinstance(kf, dict):
                    ref = self.evidence.mint(
                        session_id=sid,
                        raw_path=kf.get("path"),
                        timestamp_seconds=kf.get("timestamp"),
                        source_event_id=ev_id,
                    )
                    if ref and ref not in refs:
                        refs.append(ref)
            events.append(
                {
                    "event_id": ev_id,
                    "tier": item.get("tier"),
                    "task_run_id": item_task,
                    "start_time": meta.get("start_time"),
                    "end_time": meta.get("end_time"),
                    "status": meta.get("status"),
                    "summary": truncate_text(item.get("content") or "", self.config.max_text_chars),
                    "cua_observation": meta.get("cua_observation"),
                    "evidence_refs": refs[:2],
                }
            )
            if len(events) >= capped_limit:
                break

        return {
            "status": "ok",
            "session_id": sid,
            "tier": tier,
            "count": len(events),
            "events": events,
        }

    async def get_semantic_routines(
        self,
        *,
        session_id: str | None = None,
        workspace_id: str | None = None,
        query: str | None = None,
        min_support_count: int = 1,
        limit: int = 15,
    ) -> dict[str, Any]:
        sid = await self._resolve_session_id(session_id, workspace_id=workspace_id)
        resp = await self._request(
            "GET",
            f"/v2/sessions/{quote(sid, safe='')}/memories/graph",
            params={"scale": "30sec"},
        )
        if resp.status_code in (404, 409, 503):
            detail = self._safe_json(resp)
            return {
                "status": "not_ready",
                "session_id": sid,
                "ready": False,
                "routines": [],
                "message": detail.get("detail") or detail.get("message") or "Long-term semantic memory graph is not ready yet.",
            }
        if resp.status_code >= 400:
            raise LightMemBackendError(
                "semantic_routines_failed",
                f"Failed to load semantic memory graph (HTTP {resp.status_code}).",
                status_code=resp.status_code,
                details=self._safe_json(resp),
            )

        graph = self._safe_json(resp)
        semantic = graph.get("semantic") if isinstance(graph.get("semantic"), dict) else {}
        nodes = semantic.get("nodes") or []
        edges = semantic.get("edges") or []
        documents = graph.get("documents") if isinstance(graph.get("documents"), dict) else {}

        entity_labels = {
            str(node.get("id")): str(node.get("label") or node.get("id"))
            for node in nodes
            if isinstance(node, dict) and node.get("id")
        }

        needle = (query or "").strip().casefold()
        min_sup = max(1, int(min_support_count))
        capped_limit = max(1, min(30, int(limit)))

        candidates: list[tuple[tuple[int, int, float], dict[str, Any]]] = []
        for edge in edges:
            if not isinstance(edge, dict):
                continue
            support_count = int(edge.get("support_count") or 0)
            if support_count < min_sup:
                continue
            head = entity_labels.get(str(edge.get("source") or ""), str(edge.get("source") or ""))
            relation = str(edge.get("relation") or edge.get("label") or "")
            tail = entity_labels.get(str(edge.get("target") or ""), str(edge.get("target") or ""))
            statement = f"{head} — {relation} — {tail}"
            if needle and needle not in statement.casefold():
                continue

            doc_refs: list[str] = []
            for doc_id in (edge.get("support_doc_ids") or [])[:4]:
                doc = documents.get(str(doc_id))
                if not isinstance(doc, dict):
                    continue
                for kf in (doc.get("keyframes") or [])[:2]:
                    if isinstance(kf, dict):
                        ref = self.evidence.mint(
                            session_id=sid,
                            raw_path=kf.get("thumbnail_url") or kf.get("path"),
                            timestamp_seconds=kf.get("timestamp_seconds"),
                            source_event_id=str(doc.get("event_id") or doc_id),
                        )
                        if ref and ref not in doc_refs:
                            doc_refs.append(ref)
                    if len(doc_refs) >= 2:
                        break
                if len(doc_refs) >= 2:
                    break

            habit_strength = edge.get("habit_strength")
            habit_rank = HABIT_STRENGTH_RANK.get(str(habit_strength or "").strip().lower(), 0)
            confidence = float(edge.get("confidence")) if isinstance(edge.get("confidence"), (int, float)) else 0.0
            routine = {
                "fact_id": edge.get("id"),
                "head": head,
                "relation": relation,
                "tail": tail,
                "statement": truncate_text(statement, self.config.max_text_chars),
                "habit_strength": habit_strength,
                "support_count": support_count,
                "confidence": edge.get("confidence"),
                "support_days": edge.get("support_days") or [],
                "first_seen": edge.get("first_seen") or {},
                "last_seen": edge.get("last_seen") or {},
                "support_event_ids": (edge.get("support_event_ids") or [])[:6],
                "evidence_refs": doc_refs,
            }
            candidates.append(((habit_rank, support_count, confidence), routine))

        candidates.sort(key=lambda pair: pair[0], reverse=True)
        routines = [item for _, item in candidates[:capped_limit]]

        return {
            "status": "ok",
            "session_id": sid,
            "ready": True,
            "memory_version": graph.get("memory_version"),
            "total_semantic_facts": len(edges),
            "count": len(routines),
            "routines": routines,
        }

    async def get_evidence_frames(
        self,
        *,
        evidence_refs: list[str],
        session_id: str | None = None,
        workspace_id: str | None = None,
        include_image: bool = True,
        max_width: int | None = None,
    ) -> list[FetchedEvidenceFrame]:
        if not evidence_refs:
            raise LightMemBackendError("invalid_evidence_refs", "evidence_refs must contain at least one evidence_ref.")
        expected_sid = await self._resolve_session_id(session_id, workspace_id=workspace_id)
        width_limit = max_width if max_width is not None else self.config.default_image_max_width
        results: list[FetchedEvidenceFrame] = []

        for raw_ref in evidence_refs[: self.config.max_evidence_frames]:
            try:
                resolved = self.evidence.resolve(raw_ref, expected_session_id=expected_sid)
            except (ValueError, PermissionError) as exc:
                results.append(
                    FetchedEvidenceFrame(
                        evidence_ref=str(raw_ref),
                        session_id=expected_sid,
                        path="",
                        file_url="",
                        available=False,
                        error=str(exc),
                    )
                )
                continue

            sid = resolved["session_id"]
            rel_path = resolved["path"]
            v2_path = f"/v2/sessions/{quote(sid, safe='')}/media/{quote(rel_path, safe='/')}"
            legacy_path = f"/session/{quote(sid, safe='')}/file?path={quote(rel_path, safe='')}"
            file_url = f"{self.config.base_url}{v2_path}"

            resp = await self._request("GET", v2_path)
            if resp.status_code == 404:
                resp = await self._request("GET", legacy_path)
                if resp.status_code == 200:
                    file_url = f"{self.config.base_url}{legacy_path}"

            if resp.status_code != 200 or not resp.content:
                results.append(
                    FetchedEvidenceFrame(
                        evidence_ref=resolved["evidence_ref"],
                        session_id=sid,
                        path=rel_path,
                        file_url=file_url,
                        available=False,
                        timestamp_seconds=resolved.get("timestamp_seconds"),
                        source_event_id=resolved.get("source_event_id"),
                        error=f"Frame unavailable (HTTP {resp.status_code}).",
                    )
                )
                continue

            img_bytes: bytes | None = None
            img_fmt: str | None = None
            dims: tuple[int, int] | None = None
            if include_image:
                try:
                    img_bytes, img_fmt, dims = downscale_image_bytes(resp.content, max_width=width_limit)
                except Exception:
                    img_bytes = resp.content
                    img_fmt = "jpeg"

            results.append(
                FetchedEvidenceFrame(
                    evidence_ref=resolved["evidence_ref"],
                    session_id=sid,
                    path=rel_path,
                    file_url=file_url,
                    available=True,
                    timestamp_seconds=resolved.get("timestamp_seconds"),
                    source_event_id=resolved.get("source_event_id"),
                    image_bytes=img_bytes,
                    image_format=img_fmt,
                    dimensions=dims,
                )
            )

        return results
