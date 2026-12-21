from __future__ import annotations

import argparse
import os

from .config import LightMemMCPConfig
from .server import create_mcp_server


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the LightMem-Omni CUA MCP Server.")
    parser.add_argument(
        "--transport",
        default=os.getenv("LIGHTMEM_MCP_TRANSPORT", "stdio"),
        choices=["stdio", "streamable-http", "sse"],
        help="MCP transport protocol (default: stdio).",
    )
    parser.add_argument(
        "--base-url",
        default=None,
        help="LightMem-Omni backend URL (overrides LIGHTMEM_BASE_URL).",
    )
    parser.add_argument(
        "--workspace-id",
        default=None,
        help="Default persistent workspace_id (overrides LIGHTMEM_WORKSPACE_ID).",
    )
    parser.add_argument(
        "--host",
        default=os.getenv("LIGHTMEM_MCP_HOST", "127.0.0.1"),
        help="Host for HTTP/SSE transports.",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.getenv("LIGHTMEM_MCP_PORT", "8765")),
        help="Port for HTTP/SSE transports.",
    )
    args = parser.parse_args()

    if args.base_url:
        os.environ["LIGHTMEM_BASE_URL"] = args.base_url
    if args.workspace_id:
        os.environ["LIGHTMEM_WORKSPACE_ID"] = args.workspace_id

    config = LightMemMCPConfig.from_env()
    mcp, _ = create_mcp_server(config=config)

    if args.transport == "stdio":
        mcp.run(transport="stdio")
    else:
        if hasattr(mcp, "settings"):
            mcp.settings.host = args.host
            mcp.settings.port = args.port
        mcp.run(transport=args.transport)


if __name__ == "__main__":
    main()
