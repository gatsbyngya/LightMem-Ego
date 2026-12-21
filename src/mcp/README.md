# LightMem-Omni CUA MCP Server

Lightweight **Model Context Protocol (MCP)** server and shared-source HTTP desktop capture bridge that adds **cross-task, verifiable, episodic + semantic + visual long-term memory** (`M_cur → M_st → M_lt`) to Computer-Using Agents (CUAs) such as `QwenLM/open-computer-use` (`cua-driver`), `trycua/cua`, OpenSky, and generic MCP clients.

## Architecture: Layered Control vs. Media Transport

- **Shared Capture Source → HTTP Multipart (`POST /v2/sessions/{sid}/frames`)**: High-frequency or pre/post-action desktop screenshots bypass MCP and stream asynchronously to LightMem-Omni via `DesktopCaptureBridge`, returning a `payload_ref`.
- **MCP Control & Memory Tools (`lightmem_mcp`)**: Lightweight `stdio` or `streamable-http` MCP server exposing session lifecycle, structured action ingestion (`instruction`, `action`, `result`, `screenshot_ref`), consolidation, and evidence-backed recall.
- **Persistent Workspace Isolation**: Each `workspace_id` maps to a persistent, resumable LightMem-Omni session whose timeline monotonically advances across tasks (aligned to clean 30s episodic window boundaries). Different `workspace_id` values are strictly isolated at both the session store and `evidence_ref` security boundary.

## Exposed MCP Tools (8)

### Lifecycle & Memory Building
| Tool | Purpose |
| --- | --- |
| `start_memory_session` | Create or resume a persistent `workspace_id` session, start a new `task_run_id`, and return `frame_upload_url` + current memory summary. |
| `record_observation` | Record a structured CUA action, instruction, error, or observation linked to an HTTP-uploaded `screenshot_ref` (or optional low-freq `screenshot_base64`). |
| `finish_memory_session` | Seal tail micro-events (`seal_tail=True`) and consolidate `M_st` into long-term memory `M_lt` (sync or async). |
| `get_memory_build_status` | Query `M_cur`, `M_st`, refinement, `M_lt` episodic count, and semantic graph readiness. |

### Cross-Task Recall & Visual Verification
| Tool | Purpose |
| --- | --- |
| `search_screen_memory` | Natural-language retrieval over past desktop experiences, returning answer, time-stamped snippets, explicit `evidence_available` flag, and opaque `evidence_refs`. |
| `get_recent_events` | Inspect recent `M_st` events with structured `cua_observation` metadata and `evidence_refs`. |
| `get_semantic_routines` | Extract recurring user habits/preferences from `memory-graph` ranked by `habit_strength`, `support_count`, and `confidence`, with entity labels and evidence links. |
| `get_evidence_frames` | Fetch verifiable screenshots from signed, session-scoped `evidence_refs` (rejects arbitrary paths and cross-session refs) and return downscaled MCP `ImageContent`. |

## Quick Start

### 1. Install lightweight MCP dependencies
```bash
cd src/mcp
pip install -e .
```

### 2. Start LightMem-Omni Platform v2 Backend
```bash
cd src/backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

### 3. Run the MCP Server
```bash
# Local stdio transport (recommended for desktop CUA clients)
LIGHTMEM_BASE_URL=http://127.0.0.1:8000 LIGHTMEM_WORKSPACE_ID=my_desktop \
  python -m lightmem_mcp --transport stdio

# Remote streamable-http transport
LIGHTMEM_BASE_URL=http://127.0.0.1:8000 \
  python -m lightmem_mcp --transport streamable-http --host 0.0.0.0 --port 8765
```

### 4. Run the Deterministic Cross-Task Trajectory Replay Benchmark
```bash
python src/mcp/examples/replay_cua_trajectory.py \
  --base-url http://127.0.0.1:8000 \
  --save-evidence-dir ./evidence_out \
  --output-json ./benchmark_report.json
```

### 5. Dual-MCP Integration (`cua-driver` + `LightMem-Omni`)
See [`examples/mcp_client_configs/qwen_open_computer_use.json`](examples/mcp_client_configs/qwen_open_computer_use.json) and [`examples/cua_driver_dual_mcp_demo.py`](examples/cua_driver_dual_mcp_demo.py).

### 6. OpenSky Integration (`saadkamal/opensky`)
See [`examples/OPENSKY_INTEGRATION.md`](examples/OPENSKY_INTEGRATION.md) and [`examples/opensky_memory_sidecar.py`](examples/opensky_memory_sidecar.py).

## Running Tests
```bash
pytest -v src/mcp/tests/test_mcp_server.py
```
