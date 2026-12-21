from __future__ import annotations

import base64
from collections import OrderedDict
import hashlib
import hmac
import io
import json
from pathlib import Path, PurePosixPath
import secrets
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

from PIL import Image as PILImage

ALLOWED_IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".webp"}


def sanitize_relative_image_path(raw_path: str | None) -> str | None:
    """Return a clean POSIX relative image path, or None if unsafe/invalid."""
    if not raw_path:
        return None
    text = str(raw_path).strip().replace("\\", "/")
    if not text:
        return None

    # Extract relative path from backend /session/{sid}/file?path=... or /v2/sessions/{sid}/media/... URLs.
    if text.startswith("http://") or text.startswith("https://") or text.startswith("/"):
        parsed = urlparse(text)
        query_path = parse_qs(parsed.query).get("path")
        if query_path and query_path[0]:
            text = unquote(query_path[0]).strip().replace("\\", "/")
        elif "/media/" in parsed.path:
            text = unquote(parsed.path.split("/media/", 1)[1]).strip().replace("\\", "/")
        else:
            return None

    if text.startswith("/") or ":" in text.split("/", 1)[0]:
        return None
    posix = PurePosixPath(text)
    if posix.is_absolute() or any(part in ("..", "") for part in posix.parts):
        return None
    if posix.suffix.lower() not in ALLOWED_IMAGE_SUFFIXES:
        return None
    return posix.as_posix()


class EvidenceRegistry:
    """Mints and validates opaque, session-bound evidence_ref tokens to prevent arbitrary path access."""

    def __init__(self, *, secret_key: bytes | None = None, max_entries: int = 2048) -> None:
        self._secret = secret_key or secrets.token_bytes(32)
        self._max_entries = max_entries
        self._known: OrderedDict[str, dict[str, Any]] = OrderedDict()

    def _sign(self, payload_b64: str) -> str:
        return hmac.new(self._secret, payload_b64.encode("ascii"), hashlib.sha256).hexdigest()[:16]

    def mint(
        self,
        *,
        session_id: str,
        raw_path: str | None,
        timestamp_seconds: float | None = None,
        source_event_id: str | None = None,
    ) -> str | None:
        rel_path = sanitize_relative_image_path(raw_path)
        if not rel_path or not session_id:
            return None
        payload = {"sid": session_id, "path": rel_path}
        encoded = base64.urlsafe_b64encode(
            json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
        ).decode("ascii").rstrip("=")
        sig = self._sign(encoded)
        ref = f"evref:{encoded}.{sig}"
        meta = {
            "session_id": session_id,
            "path": rel_path,
            "timestamp_seconds": timestamp_seconds,
            "source_event_id": source_event_id,
        }
        self._known[ref] = meta
        self._known.move_to_end(ref)
        while len(self._known) > self._max_entries:
            self._known.popitem(last=False)
        return ref

    def resolve(self, ref: str, *, expected_session_id: str | None = None) -> dict[str, Any]:
        """Validate an opaque evidence_ref and enforce session scope."""
        token = str(ref or "").strip()
        if not token.startswith("evref:") or "." not in token:
            raise ValueError("Invalid evidence_ref format. Only evidence_refs returned by LightMem-Omni tools are accepted.")
        body, sig = token[len("evref:"):].rsplit(".", 1)
        if not hmac.compare_digest(self._sign(body), sig):
            raise ValueError("Unrecognized or tampered evidence_ref.")
        padded = body + "=" * (-len(body) % 4)
        try:
            decoded = json.loads(base64.urlsafe_b64decode(padded.encode("ascii")).decode("utf-8"))
        except Exception as exc:
            raise ValueError("Corrupted evidence_ref payload.") from exc
        sid = str(decoded.get("sid") or "").strip()
        rel_path = sanitize_relative_image_path(decoded.get("path"))
        if not sid or not rel_path:
            raise ValueError("Invalid evidence_ref session or path.")
        if expected_session_id and sid != expected_session_id:
            raise PermissionError(
                f"evidence_ref belongs to session '{sid}', which does not match active session '{expected_session_id}'."
            )
        cached = self._known.get(token) or {}
        return {
            "evidence_ref": token,
            "session_id": sid,
            "path": rel_path,
            "timestamp_seconds": cached.get("timestamp_seconds"),
            "source_event_id": cached.get("source_event_id"),
        }


def downscale_image_bytes(raw_bytes: bytes, *, max_width: int = 1024, jpeg_quality: int = 82) -> tuple[bytes, str, tuple[int, int]]:
    """Decode an image, downscale if wider than max_width, and return compact JPEG bytes."""
    with PILImage.open(io.BytesIO(raw_bytes)) as img:
        img_rgb = img.convert("RGB")
        width, height = img_rgb.size
        if max_width > 0 and width > max_width:
            new_height = max(1, int(round(height * (max_width / float(width)))))
            img_rgb = img_rgb.resize((max_width, new_height), PILImage.Resampling.LANCZOS)
            width, height = img_rgb.size
        out = io.BytesIO()
        img_rgb.save(out, format="JPEG", quality=jpeg_quality, optimize=True)
        return out.getvalue(), "jpeg", (width, height)


def truncate_text(text: Any, max_chars: int) -> str:
    cleaned = " ".join(str(text or "").split()).strip()
    if len(cleaned) <= max_chars:
        return cleaned
    return cleaned[: max(0, max_chars - 1)].rstrip() + "…"
