from __future__ import annotations

import base64
import json
import time
from typing import Any

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from ingress.normalization import normalize_observation_payload
from ingress.sources.http_audio import ingest_http_audio
from ingress.sources.http_frames import ingest_http_frame
from ingress.sources.text_events import ingest_text_event


class ObservationBody(BaseModel):
    schema_version: str = "1.0"
    source_id: str = "web_client"
    stream_id: str = "text/user"
    modality: str = "text"
    sequence_id: int = 0
    source_timestamp_ns: int | None = None
    clock_id: str = "device_monotonic"
    encoding: str = "utf-8"
    payload_ref: str = ""
    payload_text: str | None = None
    payload_base64: str | None = None
    duration_ns: int | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class TextObservationBody(BaseModel):
    text: str
    source_id: str = "web_client"
    stream_id: str = "text/user"
    sequence_id: int = 0
    source_timestamp_ns: int | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class CUAObservationBody(BaseModel):
    task_run_id: str | None = None
    kind: str = "agent_action"
    app: str | None = None
    url: str | None = None
    instruction: str | None = None
    action: dict[str, Any] | str | None = None
    result: str | None = None
    summary: str | None = None
    source_id: str = "cua_agent"
    stream_id: str = "cua/action"
    sequence_id: int | None = None
    source_timestamp_ns: int | None = None
    screenshot_ref: str | None = None
    screenshot_base64: str | None = None
    screenshot_encoding: str = "jpeg"
    metadata: dict[str, Any] = Field(default_factory=dict)


def _format_cua_observation_text(body: CUAObservationBody) -> str:
    parts: list[str] = []
    header_bits = [bit for bit in (body.kind, body.app, body.url) if bit]
    if header_bits:
        parts.append(f"[{' | '.join(str(b).strip() for b in header_bits)}]")
    if body.task_run_id:
        parts.append(f"Task({body.task_run_id.strip()})")
    if body.instruction and body.instruction.strip():
        parts.append(f"Instruction: {body.instruction.strip()}")
    if isinstance(body.action, dict) and body.action:
        action_desc = ", ".join(f"{k}={v}" for k, v in body.action.items() if v not in (None, ""))
        if action_desc:
            parts.append(f"Action: {action_desc}")
    elif isinstance(body.action, str) and body.action.strip():
        parts.append(f"Action: {body.action.strip()}")
    if body.result and body.result.strip():
        parts.append(f"Result: {body.result.strip()}")
    if body.summary and body.summary.strip():
        parts.append(f"Note: {body.summary.strip()}")
    text = " ; ".join(parts).strip()
    if not text:
        raise HTTPException(422, "At least one of instruction, action, result, or summary is required.")
    return text


def _check(ack):
    if not ack.accepted:
        code = {"rejected_closed": 404, "rejected_invalid": 422, "backpressure": 429}.get(ack.status, 409)
        raise HTTPException(code, detail=ack.to_dict())


def build_streams_router(*, visitor: bool = False) -> APIRouter:
    router = APIRouter(prefix="/v2/sessions/{session_id}", tags=["streams"])

    @router.post("/observations")
    async def ingest_observation(session_id: str, body: ObservationBody, request: Request):
        container = request.app.state.platform
        if visitor and body.payload_ref:
            raise HTTPException(422, "Send observation data directly in public sessions.")
        try:
            raw_bytes = base64.b64decode(body.payload_base64, validate=True) if body.payload_base64 else None
        except ValueError as exc:
            raise HTTPException(422, "Invalid base64.") from exc
        obs = normalize_observation_payload(
            session_id=session_id,
            schema_version=body.schema_version,
            source_id=body.source_id,
            stream_id=body.stream_id,
            modality=body.modality,
            sequence_id=body.sequence_id,
            source_timestamp_ns=body.source_timestamp_ns,
            clock_id=body.clock_id,
            encoding=body.encoding,
            payload_ref=body.payload_ref,
            payload_bytes=raw_bytes,
            payload_text=body.payload_text,
            duration_ns=body.duration_ns,
            metadata=body.metadata,
        )
        ack = await container.ingress_gateway.ingest(obs)
        _check(ack)
        return {"status": "ok", "ack": ack.to_dict(), "payload_ref": obs.payload_ref}

    @router.post("/frames")
    async def ingest_frame(
        session_id: str,
        request: Request,
        frame: UploadFile = File(...),
        sequence_id: int = Form(0),
        source_id: str = Form("web_camera"),
        stream_id: str = Form("camera/ego"),
        source_timestamp_ns: int | None = Form(None),
        caption: str | None = Form(None),
        metadata_json: str | None = Form(None),
    ):
        container = request.app.state.platform
        data = await frame.read(container.settings.max_frame_bytes + 1)
        meta: dict[str, Any] = {}
        if metadata_json:
            try:
                parsed = json.loads(metadata_json)
                if isinstance(parsed, dict):
                    meta.update(parsed)
            except Exception:
                pass
        if caption:
            meta["caption"] = caption
        ext = "jpeg"
        if frame.filename and "." in frame.filename:
            ext = frame.filename.rsplit(".", 1)[-1].lower()
        ack = await ingest_http_frame(
            container.ingress_gateway,
            session_id=session_id,
            frame_bytes=data,
            sequence_id=sequence_id,
            source_id=source_id,
            stream_id=stream_id,
            source_timestamp_ns=source_timestamp_ns,
            encoding=ext,
            metadata=meta,
        )
        _check(ack)
        return {"status": "ok", "ack": ack.to_dict(), "payload_ref": ack.payload_ref}

    @router.post("/chunks")
    async def ingest_video(session_id: str, request: Request, video: UploadFile = File(...),
                           sequence_id: int = Form(0, ge=0)):
        container = request.app.state.platform
        data = await video.read(container.settings.max_frame_bytes + 1)
        obs = normalize_observation_payload(session_id=session_id, modality="video", encoding="mp4",
                                            payload_bytes=data, sequence_id=sequence_id)
        ack = await container.ingress_gateway.ingest(obs)
        _check(ack)
        return {"status": "ok", "ack": ack.to_dict(), "payload_ref": ack.payload_ref}

    @router.post("/audio")
    async def ingest_audio(
        session_id: str,
        request: Request,
        audio: UploadFile = File(...),
        sequence_id: int = Form(0),
        source_id: str = Form("web_microphone"),
        stream_id: str = Form("audio/microphone"),
        source_timestamp_ns: int | None = Form(None),
        duration_ns: int | None = Form(None),
    ):
        container = request.app.state.platform
        data = await audio.read(container.settings.max_audio_bytes + 1)
        ext = "wav"
        if audio.filename and "." in audio.filename:
            ext = audio.filename.rsplit(".", 1)[-1].lower()
        ack = await ingest_http_audio(
            container.ingress_gateway,
            session_id=session_id,
            audio_bytes=data,
            sequence_id=sequence_id,
            source_id=source_id,
            stream_id=stream_id,
            source_timestamp_ns=source_timestamp_ns,
            duration_ns=duration_ns,
            encoding=ext,
        )
        _check(ack)
        return {"status": "ok", "ack": ack.to_dict(), "payload_ref": ack.payload_ref}

    @router.post("/text")
    async def ingest_text(session_id: str, body: TextObservationBody, request: Request):
        container = request.app.state.platform
        ack = await ingest_text_event(
            container.ingress_gateway,
            session_id=session_id,
            text=body.text,
            sequence_id=body.sequence_id,
            source_id=body.source_id,
            stream_id=body.stream_id,
            source_timestamp_ns=body.source_timestamp_ns,
            metadata=body.metadata,
        )
        _check(ack)
        return {"status": "ok", "ack": ack.to_dict(), "payload_ref": ack.payload_ref}

    @router.post("/cua/observations")
    async def ingest_cua_observation(session_id: str, body: CUAObservationBody, request: Request):
        container = request.app.state.platform
        if visitor and body.screenshot_ref:
            raise HTTPException(422, "Send screenshot data directly in public sessions.")
        formatted_text = _format_cua_observation_text(body)
        seq = body.sequence_id if body.sequence_id is not None else time.time_ns()
        cua_payload = {
            k: v
            for k, v in {
                "task_run_id": body.task_run_id,
                "kind": body.kind,
                "app": body.app,
                "url": body.url,
                "instruction": body.instruction,
                "action": body.action,
                "result": body.result,
                "summary": body.summary,
            }.items()
            if v is not None
        }
        meta = dict(body.metadata or {})
        meta["cua_observation"] = cua_payload
        if body.task_run_id:
            meta["task_run_id"] = body.task_run_id

        if body.screenshot_base64:
            try:
                raw_bytes = base64.b64decode(body.screenshot_base64, validate=True)
            except ValueError as exc:
                raise HTTPException(422, "Invalid screenshot_base64.") from exc
            meta["caption"] = formatted_text
            obs = normalize_observation_payload(
                session_id=session_id,
                source_id=body.source_id,
                stream_id="screen/cua",
                modality="image",
                sequence_id=seq,
                source_timestamp_ns=body.source_timestamp_ns,
                encoding=(body.screenshot_encoding or "jpeg").lower().lstrip("."),
                payload_bytes=raw_bytes,
                metadata=meta,
            )
            ack = await container.ingress_gateway.ingest(obs)
            _check(ack)
            return {
                "status": "ok",
                "ack": ack.to_dict(),
                "event_id": obs.metadata.get("_event_id"),
                "timeline_seconds": obs.metadata.get("_timeline_seconds"),
                "frame_ref": obs.metadata.get("_frame_ref") or obs.payload_ref or None,
                "caption": formatted_text,
            }

        if body.screenshot_ref:
            meta["frame_ref"] = body.screenshot_ref
        obs = normalize_observation_payload(
            session_id=session_id,
            source_id=body.source_id,
            stream_id=body.stream_id,
            modality="text",
            sequence_id=seq,
            source_timestamp_ns=body.source_timestamp_ns,
            encoding="utf-8",
            payload_text=formatted_text,
            metadata=meta,
        )
        ack = await container.ingress_gateway.ingest(obs, persist_media=False)
        _check(ack)
        return {
            "status": "ok",
            "ack": ack.to_dict(),
            "event_id": obs.metadata.get("_event_id"),
            "timeline_seconds": obs.metadata.get("_timeline_seconds"),
            "frame_ref": obs.metadata.get("_frame_ref") or None,
            "caption": formatted_text,
        }

    @router.get("/stream/metrics")
    async def stream_metrics(session_id: str, request: Request):
        container = request.app.state.platform
        harness = container.harness_service.get(session_id)
        return {
            "status": "ok",
            "ingress": container.ingress_gateway.session_metrics(session_id),
            "runtime": harness.runtime_snapshot() if harness else None,
        }

    @router.get("/media/{payload_ref:path}")
    async def get_media(session_id: str, payload_ref: str, request: Request):
        container = request.app.state.platform
        if not container.session_store.get(session_id):
            raise HTTPException(status_code=404, detail="Unknown session.")
        path = container.media_service.resolve_session_media(session_id, payload_ref)
        if not path:
            raise HTTPException(status_code=404, detail="Media file not found.")
        return FileResponse(path)

    return router
