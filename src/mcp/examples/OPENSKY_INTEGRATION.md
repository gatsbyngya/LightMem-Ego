# Integrating OpenSky (`saadkamal/opensky`) with LightMem-Omni MCP

## Architectural Assessment

Inspecting `saadkamal/opensky` (`app/main.js`, `app/headless/runner.js`, `app/headless/capture.js`, `app/commands.js`):
- OpenSky is an Electron desktop voice/screen agent with a headless Node.js action runner (`runner.js` + `capture.js`).
- As of `main`, OpenSky does **not** include a built-in external MCP client inside its Electron loop (community discussions such as PR #182 focus on exposing OpenSky as a local MCP *server* so external agents can drive OpenSky).
- Because OpenSky does not natively invoke external MCP memory tools yet, there are two clean integration patterns:

### Pattern 1 (Works Today — Zero Fork Required): Sidecar Capture + Context Brief
Use [`opensky_memory_sidecar.py`](opensky_memory_sidecar.py):
1. **During Task A (recording)**: Run the sidecar in `record` mode alongside OpenSky so sampled desktop frames stream via HTTP (`DesktopCaptureBridge`) to LightMem-Omni and consolidate into `M_lt` when the task ends:
   ```bash
   python src/mcp/examples/opensky_memory_sidecar.py record \
     --base-url http://127.0.0.1:8000 \
     --workspace-id opensky_user1 \
     --task-goal "Export quarterly report and sync to server" \
     --duration-s 30 --interval-s 3
   ```
2. **Before Task B (recall & prompt injection)**: Run the sidecar in `context` mode to query `search_screen_memory` + `get_semantic_routines` via MCP and emit a concise `opensky_custom_instructions` block ready for OpenSky's Settings → Custom Instructions (or system prompt):
   ```bash
   python src/mcp/examples/opensky_memory_sidecar.py context \
     --base-url http://127.0.0.1:8000 \
     --workspace-id opensky_user1 \
     --query "Where was the Q4 report saved and what export settings do I prefer?"
   ```

### Pattern 2 (Dual-MCP Orchestration — When OpenSky MCP Server Mode Is Enabled)
Once OpenSky exposes its MCP server interface, mount both `opensky` and `lightmem-omni` in the same MCP host (identical to the verified [`cua_driver_dual_mcp_demo.py`](cua_driver_dual_mcp_demo.py) workflow):
- External orchestrator queries `lightmem-omni` (`search_screen_memory`, `get_semantic_routines`, `get_evidence_frames`) before planning actions,
- Dispatches desktop actions to `opensky` (with OpenSky's local approval guardrails),
- Streams pre/post-action frames to LightMem-Omni HTTP `/frames` and logs structured outcomes via `record_observation`.
