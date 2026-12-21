from __future__ import annotations

import io
import json
import time
from typing import Any

import httpx
from PIL import Image


class DesktopCaptureBridge:
    """Shared-source CUA capture helper that streams sampled frames over HTTP outside MCP."""

    def __init__(
        self,
        frame_upload_url: str,
        *,
        api_token: str | None = None,
        source_id: str = "cua_desktop_capture",
        stream_id: str = "screen/desktop",
        timeout_s: float = 20.0,
    ) -> None:
        self.frame_upload_url = frame_upload_url
        self.api_token = api_token
        self.source_id = source_id
        self.stream_id = stream_id
        self.timeout_s = timeout_s
        self._seq = 0
        self._client: httpx.AsyncClient | None = None

    def _headers(self) -> dict[str, str]:
        if not self.api_token:
            return {}
        return {
            "Authorization": f"Bearer {self.api_token}",
            "X-Em2Mem-Admin-Token": self.api_token,
        }

    def _get_client(self) -> httpx.AsyncClient:
        if self._client is None:
            is_local = any(
                self.frame_upload_url.startswith(prefix)
                for prefix in ("http://127.0.0.1", "http://localhost", "http://[::1]", "https://127.0.0.1", "https://localhost")
            )
            self._client = httpx.AsyncClient(timeout=self.timeout_s, trust_env=not is_local)
        return self._client

    async def aclose(self) -> None:
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    async def upload_frame(
        self,
        image_bytes: bytes,
        *,
        filename: str = "screen.jpg",
        content_type: str = "image/jpeg",
        sequence_id: int | None = None,
        source_timestamp_ns: int | None = None,
        caption: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Upload one sampled desktop screenshot directly to LightMem-Omni HTTP frames endpoint."""
        if sequence_id is None:
            self._seq += 1
            seq = self._seq
        else:
            seq = int(sequence_id)
            self._seq = max(self._seq, seq)

        ts_ns = source_timestamp_ns if source_timestamp_ns is not None else time.time_ns()
        data: dict[str, str] = {
            "sequence_id": str(seq),
            "source_id": self.source_id,
            "stream_id": self.stream_id,
            "source_timestamp_ns": str(ts_ns),
        }
        if caption:
            data["caption"] = caption
        if metadata:
            data["metadata_json"] = json.dumps(metadata, ensure_ascii=False)

        t0 = time.perf_counter()
        resp = await self._get_client().post(
            self.frame_upload_url,
            headers=self._headers(),
            files={"frame": (filename, image_bytes, content_type)},
            data=data,
        )
        latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        resp.raise_for_status()
        payload = resp.json()
        return {
            "payload_ref": payload.get("payload_ref") or (payload.get("ack") or {}).get("payload_ref"),
            "sequence_id": seq,
            "timestamp_ms": ts_ns // 1_000_000,
            "upload_latency_ms": latency_ms,
            "ack": payload.get("ack"),
        }

    async def upload_pil_image(
        self,
        image: Image.Image,
        *,
        max_width: int = 1280,
        jpeg_quality: int = 85,
        **kwargs: Any,
    ) -> dict[str, Any]:
        rgb = image.convert("RGB")
        if max_width > 0 and rgb.width > max_width:
            new_h = max(1, int(round(rgb.height * (max_width / float(rgb.width)))))
            rgb = rgb.resize((max_width, new_h), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=jpeg_quality, optimize=True)
        return await self.upload_frame(buf.getvalue(), filename="screen.jpg", content_type="image/jpeg", **kwargs)

    async def capture_screen_and_upload(self, **kwargs: Any) -> dict[str, Any]:
        """Capture the current local desktop via PIL.ImageGrab and upload it over HTTP."""
        from PIL import ImageGrab

        screenshot = ImageGrab.grab()
        return await self.upload_pil_image(screenshot, **kwargs)
