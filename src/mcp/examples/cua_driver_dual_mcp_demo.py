from __future__ import annotations

"""Dual-MCP Orchestration Demo: cua-driver (QwenLM/open-computer-use) + LightMem-Omni MCP.

Connects to TWO standard MCP servers at the same time:
  1. `cua-driver`: observes desktop state (`get_desktop_state`, `list_windows`) and performs desktop control.
  2. `lightmem-omni`: stores shared-source screenshots (via HTTP DesktopCaptureBridge) + structured CUA actions,
     consolidates them into long-term memory (M_lt), and recalls cross-task memories & evidence frames.

Usage example:
  python examples/cua_driver_dual_mcp_demo.py \
      --lightmem-url http://127.0.0.1:18192 \
      --workspace-id desk_demo \
      --cua-command "npx -y @anthropic-ai/cua-driver" \
      --recall-query "Where did I save the quarterly report?"
"""

import argparse
import asyncio
import base64
import json
import os
from pathlib import Path
import shlex
import sys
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


def _extract_image_bytes(res: Any) -> bytes | None:
    for blk in res.content:
        if getattr(blk, "type", None) == "image" and getattr(blk, "data", None):
            return base64.b64decode(blk.data)
    return None


async def run_dual_mcp_demo(
    *,
    lightmem_url: str,
    workspace_id: str,
    cua_command: str,
    python_exe: str,
    task_goal: str,
    recall_query: str,
    consolidate: bool,
) -> dict[str, Any]:
    lm_env = dict(os.environ)
    lm_env["LIGHTMEM_BASE_URL"] = lightmem_url
    lm_env["PYTHONPATH"] = str(MCP_ROOT) + (os.pathsep + lm_env["PYTHONPATH"] if lm_env.get("PYTHONPATH") else "")

    lm_params = StdioServerParameters(
        command=python_exe,
        args=["-m", "lightmem_mcp", "--transport", "stdio", "--base-url", lightmem_url],
        env=lm_env,
    )

    cua_parts = [p.strip('"').strip("'") for p in shlex.split(cua_command, posix=(os.name != "nt"))]
    cua_params = StdioServerParameters(command=cua_parts[0], args=cua_parts[1:], env=dict(os.environ))

    async with stdio_client(lm_params) as (lm_r, lm_w), stdio_client(cua_params) as (cua_r, cua_w):
        async with ClientSession(lm_r, lm_w) as lm_mcp, ClientSession(cua_r, cua_w) as cua_mcp:
            await lm_mcp.initialize()
            await cua_mcp.initialize()

            # 1. Start / resume persistent LightMem-Omni workspace session
            start = _extract_json(
                await lm_mcp.call_tool(
                    "start_memory_session",
                    {"workspace_id": workspace_id, "task_goal": task_goal},
                )
            )
            assert start.get("status") == "ok", f"LightMem start failed: {start}"

            # 2. Pre-action memory recall before touching the desktop
            pre_recall = _extract_json(
                await lm_mcp.call_tool("search_screen_memory", {"query": recall_query, "max_evidence": 4})
            )
            routines = _extract_json(await lm_mcp.call_tool("get_semantic_routines", {"limit": 5}))

            # 3. Shared-source capture via cua-driver (read-only desktop snapshot + window list)
            windows_res = _extract_json(await cua_mcp.call_tool("list_windows", {}))
            desktop_res = await cua_mcp.call_tool("get_desktop_state", {"max_image_dimension": 1280})
            png_bytes = _extract_image_bytes(desktop_res)

            frame_ref = None
            if png_bytes:
                bridge = DesktopCaptureBridge(start["frame_upload_url"], source_id="cua_driver_mcp")
                try:
                    uploaded = await bridge.upload_frame(png_bytes, filename="cua_desktop.png", content_type="image/png")
                    frame_ref = uploaded.get("payload_ref")
                finally:
                    await bridge.aclose()

            window_summary = str(windows_res)[:350]
            obs = _extract_json(
                await lm_mcp.call_tool(
                    "record_observation",
                    {
                        "kind": "screen_observation",
                        "app": "Desktop",
                        "instruction": task_goal,
                        "action": {"type": "get_desktop_state", "driver": "cua-driver"},
                        "result": f"Observed active desktop windows: {window_summary}",
                        "screenshot_ref": frame_ref,
                    },
                )
            )

            fin = None
            if consolidate:
                fin = _extract_json(
                    await lm_mcp.call_tool("finish_memory_session", {"consolidate": True, "wait": True})
                )

            return {
                "status": "ok",
                "workspace_id": workspace_id,
                "session_id": start["session_id"],
                "resumed": start.get("resumed"),
                "pre_action_recall": pre_recall,
                "semantic_routines": routines,
                "captured_frame_ref": frame_ref,
                "recorded_observation": obs,
                "consolidation": fin,
            }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run cua-driver + LightMem-Omni dual-MCP demo.")
    parser.add_argument("--lightmem-url", default=os.getenv("LIGHTMEM_BASE_URL", "http://127.0.0.1:8000"))
    parser.add_argument("--workspace-id", default="cua_dual_mcp_demo")
    parser.add_argument("--cua-command", required=True, help="Command line launching the cua-driver MCP stdio server.")
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--task-goal", default="Inspect desktop state and recall prior task context")
    parser.add_argument("--recall-query", default="Where was the last exported report saved?")
    parser.add_argument("--no-consolidate", action="store_true")
    args = parser.parse_args()

    out = asyncio.run(
        run_dual_mcp_demo(
            lightmem_url=args.lightmem_url.rstrip("/"),
            workspace_id=args.workspace_id,
            cua_command=args.cua_command,
            python_exe=args.python,
            task_goal=args.task_goal,
            recall_query=args.recall_query,
            consolidate=not args.no_consolidate,
        )
    )
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
