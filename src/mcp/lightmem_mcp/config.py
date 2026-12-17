from __future__ import annotations

from dataclasses import dataclass
import os


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _env_float(name: str, default: float) -> float:
    raw = os.getenv(name)
    if raw is None or not raw.strip():
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def _env_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None or not raw.strip():
        return default
    try:
        return int(raw)
    except ValueError:
        return default


@dataclass(frozen=True)
class LightMemMCPConfig:
    base_url: str = "http://127.0.0.1:8000"
    api_token: str | None = None
    default_workspace_id: str | None = None
    pinned_session_id: str | None = None
    strict_session_pin: bool = False
    default_harness_id: str = "em2mem_online"
    default_model_id: str | None = None
    default_transport_id: str = "http_frame_audio"
    request_timeout_s: float = 30.0
    query_timeout_s: float = 90.0
    consolidate_timeout_s: float = 180.0
    max_text_chars: int = 500
    max_evidence_frames: int = 4
    default_image_max_width: int = 1024

    @classmethod
    def from_env(cls) -> "LightMemMCPConfig":
        base_url = (os.getenv("LIGHTMEM_BASE_URL") or "http://127.0.0.1:8000").strip().rstrip("/")
        workspace = (os.getenv("LIGHTMEM_WORKSPACE_ID") or "").strip() or None
        session = (os.getenv("LIGHTMEM_SESSION_ID") or "").strip() or None
        model_id = (os.getenv("LIGHTMEM_MODEL_ID") or "").strip() or None
        token = (os.getenv("LIGHTMEM_API_TOKEN") or "").strip() or None
        return cls(
            base_url=base_url,
            api_token=token,
            default_workspace_id=workspace,
            pinned_session_id=session,
            strict_session_pin=_env_bool("LIGHTMEM_STRICT_SESSION_PIN", False),
            default_harness_id=(os.getenv("LIGHTMEM_HARNESS_ID") or "em2mem_online").strip(),
            default_model_id=model_id,
            default_transport_id=(os.getenv("LIGHTMEM_TRANSPORT_ID") or "http_frame_audio").strip(),
            request_timeout_s=_env_float("LIGHTMEM_REQUEST_TIMEOUT_S", 30.0),
            query_timeout_s=_env_float("LIGHTMEM_QUERY_TIMEOUT_S", 90.0),
            consolidate_timeout_s=_env_float("LIGHTMEM_CONSOLIDATE_TIMEOUT_S", 180.0),
            max_text_chars=max(120, _env_int("LIGHTMEM_MAX_TEXT_CHARS", 500)),
            max_evidence_frames=max(1, min(8, _env_int("LIGHTMEM_MAX_EVIDENCE_FRAMES", 4))),
            default_image_max_width=max(256, min(2048, _env_int("LIGHTMEM_IMAGE_MAX_WIDTH", 1024))),
        )
