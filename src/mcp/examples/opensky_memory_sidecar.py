from __future__ import annotations

"""Non-invasive LightMem-Omni memory sidecar for OpenSky (saadkamal/opensky).

Because OpenSky currently runs as a standalone Electron desktop agent (without a built-in
external MCP client), this sidecar integrates LightMem-Omni in two complementary ways:
  1. `context` mode: Queries LightMem-Omni over MCP (`search_screen_memory` + `get_semantic_routines`)
     and outputs a concise memory brief ready for OpenSky's Custom Instructions / task prompt.
  2. `record` mode: Captures low-frequency desktop screenshots over HTTP (`DesktopCaptureBridge`)
     while OpenSky executes a desktop task, records task metadata via MCP, and consolidates into M_lt.
"""

import argparse
import asyncio
import json
import os
from pathlib import Path
import sys
import time
from typing import Any

from mcp import ClientSession, StdioServerParameters, stdio_client

MCP_ROOT = Path(__file__).resolve().parents[1]
if str(MCP_ROOT) not in sys.path:
    sys.path.insert(0, str(MCP_ROOT))

from collectors.desktop_bridge import DesktopCaptureBridge


def _extract_json(res: Any) -> dict[str, Any]:
    for blk in res.content:
        if getattr(blk, "type", None) == "text" and getattr(blk, "text", None):
            try:
                return json.loads(blk.text)
            except json.JSONDecodeError:
                return {"raw_text": blk.text}
    return {}


def _mcp_params(base_url: str, python_exe: str, model_id: str | None) -> StdioServerParameters:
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


async def build_opensky_context(
    *,
    base_url: str,
    workspace_id: str,
    query: str,
    python_exe: str,
    model_id: str | None,
) -> dict[str, Any]:
    params = _mcp_params(base_url, python_exe, model_id)
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as mcp:
            await mcp.initialize()
            start = _extract_json(await mcp.call_tool("start_memory_session", {"workspace_id": workspace_id}))
            recall = _extract_json(await mcp.call_tool("search_screen_memory", {"query": query, "max_evidence": 5}))
            routines = _extract_json(await mcp.call_tool("get_semantic_routines", {"limit": 8}))

            lines = [
                f"# LightMem-Omni Prior Memory Brief (workspace={workspace_id})",
                f"Query: {query}",
                f"Recalled Summary: {recall.get('answer', 'No matching memory.')}",
            ]
            routine_items = routines.get("routines") or []
            if routine_items:
                lines.append("Known User Routines / Preferences:")
                for item in routine_items[:6]:
                    lines.append(f"- {item.get('statement')} (support={item.get('support_count')})")
            return {
                "status": "ok",
                "session_id": start.get("session_id"),
                "workspace_id": workspace_id,
                "opensky_custom_instructions": "\n".join(lines),
                "recall": recall,
                "routines_count": len(routine_items),
            }


async def record_opensky_session(
    *,
    base_url: str,
    workspace_id: str,
    task_goal: str,
    duration_s: float,
    interval_s: float,
    python_exe: str,
    model_id: str | None,
    consolidate: bool,
) -> dict[str, Any]:
    params = _mcp_params(base_url, python_exe, model_id)
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as mcp:
            await mcp.initialize()
            start = _extract_json(
                await mcp.call_tool(
                    "start_memory_session",
                    {"workspace_id": workspace_id, "task_goal": task_goal},
                )
            )
            bridge = DesktopCaptureBridge(start["frame_upload_url"], source_id="opensky_sidecar")
            captured = []
            deadline = time.monotonic() + max(1.0, duration_s)
            try:
                idx = 0
                while time.monotonic() < deadline:
                    idx += 1
                    up = await bridge.capture_screen_and_upload(max_width=1280)
                    obs = _extract_json(
                        await mcp.call_tool(
                            "record_observation",
                            {
                                "kind": "screen_observation",
                                "app": "OpenSky Desktop",
                                "instruction": task_goal,
                                "summary": f"Periodic OpenSky desktop capture #{idx}",
                                "screenshot_ref": up["payload_ref"],
                                "timestamp_ms": up["timestamp_ms"],
                            },
                        )
                    )
                    captured.append({"step": idx, "frame_ref": up["payload_ref"], "event_id": obs.get("event_id")})
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        break
                    await asyncio.sleep(min(interval_s, remaining))
            finally:
                await bridge.aclose()

            fin = None
            if consolidate:
                fin = _extract_json(
                    await mcp.call_tool("finish_memory_session", {"consolidate": True, "wait": True})
                )
            return {
                "status": "ok",
                "session_id": start.get("session_id"),
                "workspace_id": workspace_id,
                "captured_steps": len(captured),
                "consolidation": fin,
            }


def main() -> None:
    parser = argparse.ArgumentParser(description="LightMem-Omni memory sidecar for OpenSky.")
    parser.add_argument("mode", choices=["context", "record"])
    parser.add_argument("--base-url", default=os.getenv("LIGHTMEM_BASE_URL", "http://127.0.0.1:8000"))
    parser.add_argument("--workspace-id", default="opensky_desktop")
    parser.add_argument("--model-id", default=os.getenv("LIGHTMEM_MODEL_ID"))
    parser.add_argument("--query", default="What files, preferences, or errors occurred in recent tasks?")
    parser.add_argument("--task-goal", default="OpenSky desktop session")
    parser.add_argument("--duration-s", type=float, default=15.0)
    parser.add_argument("--interval-s", type=float, default=3.0)
    parser.add_argument("--no-consolidate", action="store_true")
    args = parser.parse_args()

    if args.mode == "context":
        out = asyncio.run(
            build_opensky_context(
                base_url=args.base_url.rstrip("/"),
                workspace_id=args.workspace_id,
                query=args.query,
                python_exe=sys.executable,
                model_id=args.model_id,
            )
        )
    else:
        out = asyncio.run(
            record_opensky_session(
                base_url=args.base_url.rstrip("/"),
                workspace_id=args.workspace_id,
                task_goal=args.task_goal,
                duration_s=args.duration_s,
                interval_s=args.interval_s,
                python_exe=sys.executable,
                model_id=args.model_id,
                consolidate=not args.no_consolidate,
            )
        )
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
