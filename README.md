<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/hero_lockup_dark.png">
    <img src="./figs/hero_lockup.png" width="100%" alt="LightMem-Ego: Your AI Memory for Everyday Life">
  </picture>
</div>

<p align="center">
  <b>An open-source, self-hostable multimodal memory system for smart glasses, phones, and desktop agents (via MCP).</b>
</p>

<p align="center">
  <a href="https://arxiv.org/abs/2607.11487"><img src="https://img.shields.io/badge/arXiv-2607.11487-b31b1b?logo=arxiv&logoColor=white" alt="arXiv"></a>
  <img src="https://img.shields.io/badge/AAAI%202027%20Demo-Accepted-1f6feb" alt="AAAI 2027 Demo">
  <a href="https://huggingface.co/papers/2607.11487"><img src="https://img.shields.io/badge/HuggingFace-Paper-yellow?logo=huggingface&logoColor=white" alt="Hugging Face Paper"></a>
  <a href="https://arxiv.org/abs/2609.00551"><img src="https://img.shields.io/badge/EM%C2%B2Mem-2609.00551-b31b1b?logo=arxiv&logoColor=white" alt="EM²Mem paper"></a>
  <img src="https://img.shields.io/badge/EMNLP%202026%20Findings-Accepted-blueviolet" alt="EMNLP 2026 Findings">
  <a href="https://github.com/zjunlp/LightMem-Ego/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="#quick-start"><b>🚀 Quick Start</b></a> &nbsp;·&nbsp;
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><b>🎬 Watch the Demo</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/zjunlp/LightMem-Ego/releases/download/v1.0.0/app-release.apk"><b>📱 Glasses APK</b></a> &nbsp;·&nbsp;
  <a href="#mcp-server"><b>🔌 CUA MCP Server</b></a>
</p>

<p align="center">
  <b>English</b> &nbsp;·&nbsp; <a href="README_zh.md"><b>简体中文</b></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10--3.12-3776AB?logo=python&logoColor=white" alt="Python 3.10-3.12">
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/React%2019-61DAFB?logo=react&logoColor=black" alt="React 19">
  <img src="https://img.shields.io/badge/Vite-646CFF?logo=vite&logoColor=white" alt="Vite">
  <img src="https://img.shields.io/badge/Android-3DDC84?logo=android&logoColor=white" alt="Android">
  <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/MCP-Server-6E56CF" alt="MCP Server">
</p>

<p align="center">
  <b>LightMem-Ego</b> is the end-to-end system; its long-term tier (<code>M_lt</code>) is powered by <a href="https://arxiv.org/abs/2609.00551"><b>EM²Mem</b></a> (EMNLP 2026 Findings), part of the ZJUNLP <a href="https://github.com/zjunlp/LightMem">LightMem</a> project family.
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/research_strip_dark.png">
    <img src="./figs/research_strip.png" width="88%" alt="EM²Mem versus the strongest baseline: 76.8 Video-MME (L), 67.7 Ego-R1 Bench, 66.0 EgoLifeQA, 4.67 times faster per query">
  </picture>
</div>

<details open>
<summary><b>📑 Table of contents</b></summary>
<ul>
  <li><a href="#news">📢 News</a></li>
  <li><a href="#demo">🎬 Demo</a></li>
  <li><a href="#why">🎯 Why LightMem-Ego</a></li>
  <li><a href="#scenarios">💬 What You Can Ask</a></li>
  <li><a href="#quick-start">🚀 Quick Start</a></li>
  <li><a href="#mcp-server">🔌 CUA MCP Server</a></li>
  <li><a href="#workspace">🧠 Memory Workspace</a></li>
  <li><a href="#architecture">🏗️ How It Works</a></li>
  <li><a href="#results">📊 Results</a></li>
  <li><a href="#comparison">🆚 How It Compares</a></li>
  <li><a href="#repository-layout">📦 Repository Layout</a></li>
  <li><a href="#roadmap">🗺️ Roadmap</a></li>
  <li><a href="#citation">📄 Citation</a></li>
  <li><a href="#related-works">🔗 Related Projects</a></li>
  <li><a href="#license">⚖️ License</a></li>
  <li><a href="#privacy">🔐 Privacy</a></li>
</ul>
</details>

---

<div id="news"></div>

## 📢 News

- **[2026-12]** 🔌 **CUA MCP Server** — adds persistent, visually verifiable cross-task long-term memory for desktop Computer-Using Agents. See the [MCP guide](src/mcp/README.md).
- **[2026-12]** 🧩 **Modular Platform Refactor** — refactors the system into a pluggable multi-harness platform with a redesigned Web **Playground** where you can switch agent harnesses, input sources, and models independently. See the [platform guide](src/backend/docs/platform_v2.md).
- **[2026-11]** 🎉🎉🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) has been accepted to **AAAI 2027 Demo**!
- **[2026-11]** 🖥️ The web workspace adds **saved-video replay and uploads**, a standalone **memory browser**, administrator-gated **editing**, and JSON/TXT **memory import** and JSON **export**. Online **memory updates** refine retrieval, timestamped **evidence selection**, and versioned publication. See the [frontend guide](src/clients/web/README.md) and [backend update notes](src/backend/docs/online_memory_upgrade.md).
- **[2026-09]** ✨ **Multi-session** support, online memory **editing**, and streaming answers land in the backend and web UI.
- **[2026-08]** 🎉🎉🎉 [**EM²Mem: Event-Centric Multimodal Memory for Large Language Models**](https://arxiv.org/abs/2609.00551) — the long-term memory engine behind this backend — has been accepted to **EMNLP 2026 Findings**!
- **[2026-07-13]** 📄 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) is released on arXiv.
- **[2026-07]** 📦 **v1.0.0 released** — [download the Rokid AI Glass APK](https://github.com/zjunlp/LightMem-Ego/releases/tag/v1.0.0) and reproduce the full stack with [Docker](https://github.com/zjunlp/LightMem-Ego/blob/main/deploy/DOCKER.md).
- **[2026-05]** 🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://github.com/zjunlp/LightMem-Ego) is open-sourced.

---

<div id="demo"></div>

## 🎬 Demo

Ask the glasses a question in the middle of your day, and get an answer grounded in what you actually saw and heard. Prefer typing? Join the same live session from the web page.

<p align="center">
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><img src="./figs/demo_v2.gif" width="85%" alt="The glasses record; the user asks where a plastic bottle was placed; the answer comes back with the timestamped evidence"></a>
</p>

<div align="center">
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/demo_caption_v3_dark.png"><img src="./figs/demo_caption_v3.png" width="81%" alt="Ask on the glasses, get a memory-grounded answer on the HUD — watch the full demo."></picture></a>
</div>

<p align="center">
  <a href="https://www.youtube.com/watch?v=BZuIxn00xlc"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/watch_youtube_dark.png"><img src="./figs/watch_youtube.png" height="34" alt="Watch the full demo on YouTube"></picture></a>
  &nbsp;&nbsp;<a href="https://www.bilibili.com/video/BV1oANw62EA3/"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/watch_bilibili_dark.png"><img src="./figs/watch_bilibili.png" height="34" alt="Watch the full demo on Bilibili"></picture></a>
</p>

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="./src/clients/glasses/rokid/assets/glass_1_01.png" width="250" alt="Asking a question on Rokid AI Glasses">
      <br><b>Hands-free on Rokid AI Glasses</b><br>Ask by voice or preset question
    </td>
    <td align="center" width="50%">
      <img src="./src/clients/glasses/rokid/assets/demo_slide7_cropped_for_emnlp_01.png" width="250" alt="Memory-grounded answer over a real-world scene">
      <br><b>Answers grounded in memory</b><br>Timestamps + visual evidence
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="./src/clients/glasses/rokid/assets/frontend_rokid.png" width="620" alt="Asking typed questions about the same live session from the web">
      <br><b>Same session on the web</b><br>Type questions when speaking isn't convenient
    </td>
  </tr>
</table>

<div align="center">
  <img src="./figs/web_platform_home.png" width="85%" alt="LightMem-Ego web platform home UI with Playground, Memory Studio, Scenarios, and Devices modules">
  <br><b>Web platform UI</b> — Playground, Memory Studio, Scenarios, and Devices in one interface
</div>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/feature_strip_v2_dark.png">
    <img src="./figs/feature_strip_v2.png" width="100%" alt="Runs on glasses and phones; self-hostable; timestamped evidence; three-tier memory">
  </picture>
</div>

<h5 align="center">⭐ If LightMem-Ego is useful to you, a star helps more people find it.</h5>

---

<div id="why"></div>

## 🎯 Why LightMem-Ego

- 🎥 **Always-on egocentric capture** — streams first-person camera frames and microphone audio from Rokid AI Glasses or a phone.
- 🧠 **Three-tier memory** — a rolling *current* memory, *short-term* micro-events, and consolidated *long-term* episodes, routines, and preferences.
- ⏱️ **Aligned multimodal timeline** — within each session, frames, audio chunks, ASR transcripts, and metadata share one unified timeline, with full multi-session support.
- 🔍 **Memory-grounded answers** — every answer ships with the timestamped visual and transcript evidence behind it.
- 🖥️ **Video and memory workspace** — replay saved videos, upload new ones, inspect memory graphs, and edit event descriptions with versioning and rollback. The pages share Chinese/English, light/dark themes, and font-size preferences.
- 📂 **Portable text memories** — import JSON/TXT into a new queryable session and export individual memory records as JSON.
- 👓 **Glasses and web, one session** — start capture on the glasses, keep asking from the web page in the same live session.
- 🧩 **Pluggable multi-harness platform** — decouples input sources (glasses, browser, videos), agent harnesses, and model backbones so researchers can plug in new memory algorithms or reproduce other papers without rebuilding capture, replay, or UI infrastructure.
- 🔌 **MCP server for Computer-Using Agents (CUAs)** — ships a lightweight Model Context Protocol (`stdio` / `streamable-http`) server (`src/mcp/`) that gives desktop agents (`cua-driver`, `trycua/cua`, OpenSky, and generic MCP clients) persistent, workspace-isolated, visually verifiable long-term memory.
- 🔒 **Privacy-first & self-hostable** — all captured media, transcripts, and memories stay on your own machine (`docker compose up --build`), and pointing `OPENAI_BASE_URL`, embeddings, and WhisperX ASR to local models enables a fully offline, zero-cloud-egress deployment. See [Privacy](#privacy) for production hardening.

Text memory systems only know what you typed, live assistants only know the current scene, and video systems only let you search afterwards. LightMem-Ego covers all three — the system-by-system table is in [How It Compares](#comparison).

---

<div id="scenarios"></div>

## 💬 What You Can Ask

| Scenario | Example question | Memory used |
| :--- | :--- | :--- |
| **Object finding** | "Where did I leave my badge?" | Current + short-term |
| **Conversation recall** | "What did the doctor tell me after checking the report?" | Short-term + transcript |
| **Day summarization** | "What did I do this afternoon?" | Short-term + long-term |
| **Routine discovery** | "What do I usually do after arriving at the office?" | Long-term semantic |
| **Live assistance** | "What am I looking at right now?" | Current |

---

<div id="quick-start"></div>

## 🚀 Quick Start

Choose your goal first:

- **Run the interactive LightMem-Ego system**: follow [Docker](#docker) (recommended) or [Building from source](#building-from-source) below.
- **Reproduce offline paper benchmarks**: see [`research/em2mem/README.md`](research/em2mem/README.md) for the EM²Mem benchmarks (EgoLifeQA, Ego-R1 Bench, Video-MME (L)) and the [Google Drive reproduction artifacts](https://drive.google.com/drive/folders/1YZCp8O7Sje-kh3mFpcwnzz19x0tUvELD) for the LightMem-Ego end-to-end evaluation dataset.

> [!IMPORTANT]
> **Prerequisites**
> - **LLM (required)**: an OpenAI-compatible **vision-capable LLM (VLM)** endpoint (base URL, API key, and model name).
> - **Text embeddings (required)**: either use an API via `EM2MEM_TEXT_EMBED_BACKEND=openai` (zero local weights, CPU-only) **or** download `Qwen/Qwen3-Embedding-4B` into `docker-data/models/Qwen3-Embedding-4B/`. Note that `EM2MEM_TEXT_EMBED_BACKEND=openai` **reuses the same `OPENAI_BASE_URL` and `OPENAI_API_KEY` as the VLM**, so your endpoint must also support `/v1/embeddings` and `EM2MEM_TEXT_EMBED_MODEL` must be a model name offered by that provider (e.g., `text-embedding-3-small` on OpenAI-compatible relays, or `text-embedding-v3` / `text-embedding-v4` on Alibaba Cloud DashScope/Bailian when using `qwen3-vl-plus`). If your VLM endpoint does not serve `/v1/embeddings`, download `Qwen/Qwen3-Embedding-4B` locally instead.
> - **Speech / ASR (optional)**: uses the [Xfyun](https://www.xfyun.cn/) **Offline Speech Transcription WebAPI (OST / 录音文件转写极速版, `ost-api.xfyun.cn`)** via `EM2MEM_XFYUN_APP_ID`, `EM2MEM_XFYUN_API_KEY`, and `EM2MEM_XFYUN_API_SECRET`. You can disable ASR first — video uploads, camera capture, visual/caption memory construction, and typed Q&A still work normally (without transcripts or voice-question transcription).
> - **GPU & local weights (optional)**: only required for [visual retrieval](#visual-retrieval) or [local Qwen](#local-qwen).

| Path | Setup | What it adds | GPU |
| :--- | :--- | :--- | :---: |
| 🐳 **[Docker (minimal)](#docker)** | Docker + VLM & embedding API | full self-hosted web UI + `M_cur`/`M_st`/`M_lt` | no |
| 👁 **[+ visual retrieval](#visual-retrieval)** | `--profile models` + local weights | frame-level visual matching + local text embeddings | yes (NVIDIA) |
| ⚡ **[+ local Qwen](#local-qwen)** | source deploy + vLLM on GPU | lower first-token latency (`Qwen/Qwen3.5-9B`) | yes (NVIDIA) |
| 👓 **[Rokid glasses](#rokid-glasses)** | demo APK, or rebuild from source for self-hosted backend | hands-free capture, HUD answers | no |
| 🔌 **[CUA MCP server](#mcp-server)** | `src/mcp` + any backend above | cross-task memory tools for desktop CUA clients | no |

> [!NOTE]
> Visual retrieval, local Qwen, Rokid glasses, and the CUA MCP server are all **independent add-ons**, not requirements. The plain Docker setup is what we run day to day — add visual retrieval when caption and transcript evidence is not enough, local Qwen when a remote API feels slow, and the MCP server to attach long-term memory to desktop agents.

<div id="docker"></div>

### 🐳 Docker (recommended)

Requires Docker Engine and **Docker Compose v2** (use `docker compose`, not legacy `docker-compose` v1).

```bash
git clone https://github.com/zjunlp/LightMem-Ego.git
cd LightMem-Ego
cp deploy/.env.example .env
```

> [!WARNING]
> **Edit the matching keys inside the `.env` copied from `deploy/.env.example` — do NOT replace the entire file with only the snippet below.** Clearing the file would lose required defaults such as `EM2MEM_VISUAL_BACKEND=mock` and `EM2MEM_AUTO_*=1`.

Update these keys in `.env` for a **minimal (CPU-only, zero local weights)** setup:

```bash
# 1. OpenAI-compatible vision-capable LLM (all 4 can use the same VLM)
OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://your-openai-compatible-endpoint/v1
EM2MEM_MEMORY_MODEL=gpt-4o-mini           # or gpt-4.1-mini, qwen3-vl-plus, etc.
EM2MEM_QUERY_RESPOND_MODEL=gpt-4o-mini
EM2MEM_MST_REFINE_MODEL=gpt-4o-mini
EM2MEM_MST_EPISODIC_MODEL=gpt-4o-mini

# 2. Text embeddings via API (reuses OPENAI_BASE_URL & OPENAI_API_KEY above;
#    skip downloading Qwen3-Embedding-4B)
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-3-small   # DashScope: text-embedding-v3 / text-embedding-v4

# 3. Speech ASR (optional, Xfyun OST / 录音文件转写极速版):
#    fill these three credentials to enable speech transcription:
# EM2MEM_XFYUN_APP_ID=your-app-id
# EM2MEM_XFYUN_API_KEY=your-api-key
# EM2MEM_XFYUN_API_SECRET=your-api-secret
#    or disable ASR to test video/text workflows without an Xfyun account:
EM2MEM_SKIP_ASR=1
EM2MEM_STREAM_ASR_ENABLED=0
EM2MEM_AUDIO_ASR_ENABLED=0
```

- All four `EM2MEM_*_MODEL` entries receive image frames, so they must support vision input (VLM).
- `EM2MEM_TEXT_EMBED_BACKEND=openai` **reuses `OPENAI_BASE_URL` and `OPENAI_API_KEY`**, so make sure that endpoint supports `/v1/embeddings` and `EM2MEM_TEXT_EMBED_MODEL` matches a model name offered by that provider.
- `deploy/.env.example` defaults to `EM2MEM_TEXT_EMBED_BACKEND=local` pointing to `/data/em2mem/models/Qwen3-Embedding-4B`; switching to `openai` avoids downloading local weights.
- **Port conflict?** If `8080` or `8000` is already in use, change `FRONTEND_PORT` and `BACKEND_PORT` in `.env` (and update `EM2MEM_CORS_ORIGINS` if you access the backend directly).

Start the stack:

```bash
docker compose up --build
```

Open **http://localhost:8080**. The web container proxies `/api` to the backend, so no CORS setup is needed. The first build takes a few minutes.

To stop the stack later (runtime data in `docker-data/` is preserved):

```bash
docker compose down
```

By default `EM2MEM_VISUAL_BACKEND=mock`, so retrieval runs on captions and transcripts. Current memory, short-term micro-events, long-term consolidation and evidence-grounded answers all behave as in the [demo](#demo) — only frame-level visual matching is off.

> [!TIP]
> **Remote servers & mobile browsers:** Browsers block camera and microphone access (`getUserMedia`) on non-`localhost` plain HTTP URLs (such as `http://<server-ip>:8080`). If you deploy on a remote GPU server, forward the port via SSH (`ssh -L 8080:127.0.0.1:8080 <user>@<server>`) and open `http://localhost:8080` on your laptop, or put HTTPS/TLS in front (required for mobile browsers).

### ✅ Verify your setup

*(The URLs below use the default Docker port `8080`; for source deployments, replace `8080` with Vite's default port `5173`.)*

1. **Check backend health:**
   ```bash
   curl http://localhost:8000/ping
   # or through the web proxy:
   curl http://localhost:8080/api/ping
   ```
   Expected JSON response:
   ```json
   {"status":"ok","message":"Em2Mem API is running"}
   ```
   If something looks stuck, inspect container logs with `docker compose logs -f backend-api backend-workers`, or check the key worker logs in `docker-data/logs/` (Docker: `preprocess.log`, `memory.log`, `refine.log`, `query.log`) or `src/backend/logs/workers/` (source).
2. **Zero-hardware end-to-end test (offline video):** open **http://localhost:8080/history-demo/**, upload a short test video (MP4/MOV/WebM/MKV/AVI, ≤ 95 MiB), and wait for memory and index construction to finish (typically tens of seconds to a couple of minutes for a short clip, depending on VLM API latency). Then ask a question — you should receive an answer with timestamped visual/transcript evidence. *(To test built-in samples right away without uploading, open **`/#/playground`**: `mock-vlm` works offline at zero API cost, whereas Gemini Live requires `GEMINI_API_KEY` and `StreamHarness` requires the optional external `streamharness` package.)*
3. **Live browser capture test (optional):** open **http://localhost:8080/#/collect**, allow camera/microphone permission (requires `localhost`, SSH port forwarding, or HTTPS), start capture, and ask questions about the ongoing stream.
4. **Inspect memory graphs:** open **http://localhost:8080/memories/** to browse episodic/semantic graphs and records.

<div id="mcp-server"></div>

### 🔌 CUA MCP Server for desktop agents (optional)

Connect any MCP-compatible Computer-Using Agent (`QwenLM/open-computer-use` / `cua-driver`, `trycua/cua`, OpenSky, or generic MCP clients) to LightMem-Ego's persistent, workspace-isolated multimodal memory (`M_cur → M_st → M_lt`). Beyond recording CUA action trajectories across tasks, `lightmem_mcp` bridges egocentric and screen experiences (including glasses/web sessions) into desktop agents—surfacing recurring habits from the semantic graph (`get_semantic_routines`) and returning verifiable original screenshots on demand via signed, session-scoped `evidence_refs` (`get_evidence_frames`). High-frequency desktop screenshots bypass MCP over HTTP multipart via `DesktopCaptureBridge` (`POST /v2/sessions/{sid}/frames`), keeping the MCP channel lightweight (`stdio` or `streamable-http`).

| Category | Exposed MCP Tools (8) |
| :--- | :--- |
| **Lifecycle & ingestion** | `start_memory_session`, `record_observation`, `finish_memory_session`, `get_memory_build_status` |
| **Cross-task recall & visual verification** | `search_screen_memory`, `get_recent_events`, `get_semantic_routines`, `get_evidence_frames` |

<details>
<summary><b>Install &amp; MCP client config</b></summary>
<pre><code>cd src/mcp
pip install -e .
# Local stdio transport (recommended for desktop CUA clients):
LIGHTMEM_BASE_URL=http://127.0.0.1:8000 LIGHTMEM_WORKSPACE_ID=my_desktop \
  python -m lightmem_mcp --transport stdio
# Or remote streamable-http transport:
LIGHTMEM_BASE_URL=http://127.0.0.1:8000 \
  python -m lightmem_mcp --transport streamable-http --host 0.0.0.0 --port 8765</code></pre>
<p>Add <code>lightmem-ego</code> to your MCP client configuration (see <a href="src/mcp/examples/mcp_client_configs/qwen_open_computer_use.json"><code>qwen_open_computer_use.json</code></a> for a full dual-MCP config with <code>cua-driver</code>):</p>
<pre><code>{
  "mcpServers": {
    "lightmem-ego": {
      "command": "python",
      "args": ["-m", "lightmem_mcp", "--transport", "stdio"],
      "env": {
        "PYTHONPATH": "/path/to/LightMem-Ego/src/mcp",
        "LIGHTMEM_BASE_URL": "http://127.0.0.1:8000",
        "LIGHTMEM_WORKSPACE_ID": "desktop_default"
      }
    }
  }
}</code></pre>
</details>

Client configs, dual-MCP demos, OpenSky sidecar, and deterministic cross-task trajectory replay benchmark: [`src/mcp/README.md`](src/mcp/README.md).

### ⚙️ Optional add-ons & source deployment

<div id="visual-retrieval"></div>

<details>
<summary><b>👁 Add visual retrieval &amp; local embeddings (optional, GPU)</b></summary>
<p>Requires an <b>NVIDIA GPU</b> with the <b>NVIDIA Container Toolkit</b> installed. Running both <code>VLM2Vec-V2.0</code> and <code>Qwen3-Embedding-4B</code> model containers together works best on a GPU with <b>≥ 24 GB VRAM</b>.</p>
<blockquote><p><b>Note — Host CUDA / driver requirement:</b> <code>docker/model.Dockerfile</code> is built on <code>nvidia/cuda:13.0.2-cudnn-runtime-ubuntu24.04</code>, so the host needs an NVIDIA driver compatible with <b>CUDA 13.0</b> (run <code>nvidia-smi</code> to verify the maximum CUDA version your driver supports — typically Linux driver <b>R580+ / ≥ 580</b>).</p></blockquote>
<p>Download the weights into <code>docker-data/models/</code>:</p>
<pre><code>pip install -U huggingface_hub
huggingface-cli download Qwen/Qwen3-Embedding-4B --local-dir docker-data/models/Qwen3-Embedding-4B
huggingface-cli download VLM2Vec/VLM2Vec-V2.0 --local-dir docker-data/models/VLM2Vec-V2.0</code></pre>
<p><i>(If Hugging Face is slow in your network, prefix the commands with <code>HF_ENDPOINT=https://hf-mirror.com</code>.)</i></p>
<p>Point the backend at the Compose model services in <code>.env</code> (keep <code>EM2MEM_VLM2VEC_EMBED_URL=http://vlm2vec:18091</code> and <code>EM2MEM_TEXT_EMBED_URL=http://text-embedding:18096</code>):</p>
<pre><code>EM2MEM_VISUAL_BACKEND=remote
EM2MEM_TEXT_EMBED_BACKEND=remote</code></pre>
<p>Start the stack with the GPU model services:</p>
<pre><code>docker compose --profile models up --build</code></pre>
<p>This runs <code>vlm2vec</code> and <code>text-embedding</code> on the GPU while <code>backend-workers</code> stays CPU-only (recommended default for GPU hosts). If you also need GPU access directly inside <code>backend-workers</code>, add the GPU override:</p>
<pre><code>docker compose -f compose.yaml -f compose.gpu.yaml --profile models up --build</code></pre>
<p>Model directories must match the paths in <code>.env</code> — see <a href="deploy/DOCKER.md"><code>deploy/DOCKER.md</code></a> for details.</p>
<h4>Using source deployment (without Docker)</h4>
<p>If you deploy from source (including when combining visual retrieval with <a href="#local-qwen">local Qwen3.5-9B</a>), install GPU PyTorch in <code>src/backend/.venv</code> if needed (<code>pip install -e ".[gpu]"</code>) and download the weights into <code>src/backend/models/</code>:</p>
<pre><code>huggingface-cli download Qwen/Qwen3-Embedding-4B --local-dir src/backend/models/Qwen3-Embedding-4B
huggingface-cli download VLM2Vec/VLM2Vec-V2.0 --local-dir src/backend/models/VLM2Vec-V2.0</code></pre>
<p>Update these keys in <code>src/backend/.env</code> (keep the default <code>127.0.0.1</code> URLs, and adjust <code>EM2MEM_VLM2VEC_DEVICE</code> / <code>EM2MEM_TEXT_EMBED_CUDA_VISIBLE_DEVICES</code> to free GPU IDs on multi-GPU hosts):</p>
<pre><code>EM2MEM_VISUAL_BACKEND=remote
EM2MEM_VLM2VEC_MODEL_PATH=models/VLM2Vec-V2.0
EM2MEM_TEXT_EMBED_BACKEND=remote
EM2MEM_TEXT_EMBED_MODEL=models/Qwen3-Embedding-4B</code></pre>
<p>Then run <code>cd src/backend &amp;&amp; bash scripts/start_online_all_workers.sh</code> — it automatically starts the local <code>vlm2vec_embedding</code> and <code>qwen3_embedding</code> services alongside the workers.</p>
</details>

<div id="local-qwen"></div>

<details>
<summary><b>⚡ Local Qwen3.5-9B for lower latency (optional, GPU, source deployment)</b></summary>
<p>These helper scripts apply to <b>Linux GPU source deployments</b> (not inside the Docker backend container).</p>
<blockquote><ul><li><b>Still requires a remote API:</b> the <code>local-qwen35</code> profile <b>only serves the answer-generation (query-response) LLM locally</b> to cut first-token latency. Memory construction, short-term refinement, and retrieval still call your remote OpenAI-compatible endpoint, so <code>OPENAI_API_KEY</code> and <code>OPENAI_BASE_URL</code> remain required. Also check <code>EM2MEM_EXTERNAL_OPENAI_MODEL</code> in <code>src/backend/.env</code> — leave it blank (default) to reuse your configured remote VLM models, or set it explicitly to your remote VLM model name.</li><li><b>VRAM &amp; combining with visual retrieval:</b> serving <code>Qwen/Qwen3.5-9B</code> via vLLM (<code>--max-model-len 16384</code>, <code>--gpu-memory-utilization 0.94</code>) requires a <b>dedicated NVIDIA GPU with ≥ 24 GB VRAM</b> (e.g., RTX 3090 / 4090 / A100). It can run alongside <a href="#visual-retrieval">source-deployed visual retrieval &amp; local embeddings</a> via the same <code>start_online_all_workers.sh</code>; assign separate GPU IDs (<code>EM2MEM_LOCAL_LLM_CUDA_VISIBLE_DEVICES</code> vs. embedding/worker GPUs) or lower <code>EM2MEM_LOCAL_LLM_GPU_MEMORY_UTILIZATION</code> in <code>src/backend/.env</code> if sharing a GPU to avoid OOM.</li></ul></blockquote>
<p>The scripts create an isolated <code>.venv_vllm</code> environment, download <code>Qwen/Qwen3.5-9B</code> from ModelScope into <code>src/backend/models/Qwen3.5-9B</code>, and default to GPU 2 (<code>EM2MEM_LOCAL_LLM_CUDA_VISIBLE_DEVICES=2</code> — change it to a free GPU ID in <code>src/backend/.env</code>, e.g. <code>0</code> on a single-GPU machine). After downloading, update <code>EM2MEM_LOCAL_LLM_MODEL_PATH</code> in <code>src/backend/.env</code> from <code>/path/to/Qwen3.5-9B</code> to <code>models/Qwen3.5-9B</code> (or your actual downloaded path), and ensure <code>EM2MEM_EXTERNAL_OPENAI_MODEL</code> is either blank or set to your remote VLM model name.</p>
<pre><code>cd src/backend
bash scripts/setup_local_qwen35_env.sh
bash scripts/download_local_qwen35_model.sh
# Update EM2MEM_LOCAL_LLM_MODEL_PATH=models/Qwen3.5-9B in src/backend/.env
bash scripts/select_llm_profile.sh local-qwen35
# If workers are already running, restart them; otherwise run bash scripts/start_api.sh first:
bash scripts/stop_server_and_workers.sh --keep-api --force
bash scripts/start_online_all_workers.sh
# Smoke test:
bash scripts/local_qwen35_health.sh
.venv/bin/python scripts/smoke_test_local_qwen35.py</code></pre>
<p>Details and configuration: <a href="src/backend/README.md"><code>src/backend/README.md</code></a> and <a href="src/backend/DEPLOYMENT.md"><code>src/backend/DEPLOYMENT.md</code></a>.</p>
</details>

<div id="rokid-glasses"></div>

<details>
<summary><b>👓 Rokid AI Glasses (optional)</b></summary>
<ul><li><b>Try our hosted demo server (prebuilt APK):</b> the released <code>app-release.apk</code> has <code>API_BASE_URL</code> compiled in pointing to our hosted demo server (<code>https://lightmem-ego.zjukg.cn/api</code>) and cannot be switched to a self-hosted backend at runtime:<pre><code>adb install -r app-release.apk</code></pre></li><li><b>Connect to your own self-hosted backend (build from source, JDK + Android SDK):</b> you must edit <code>API_BASE_URL</code> in <a href="src/clients/glasses/rokid/app/src/main/java/cn/zjukg/lightmem/glass/lightmem_ego/LightMemEgoConfig.kt"><code>LightMemEgoConfig.kt</code></a> to your backend URL first, then build and install the debug APK:<pre><code>cd src/clients/glasses/rokid
./gradlew assembleDebug        # Windows: .\gradlew.bat assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk</code></pre></li></ul>
<p>Details: <a href="src/clients/glasses/rokid/README.md"><code>src/clients/glasses/rokid/README.md</code></a>.</p>
</details>

<div id="building-from-source"></div>

<details>
<summary><b>🛠️ Building from source (without Docker)</b></summary>
<p>The source helper scripts (<code>scripts/*.sh</code>) are Linux bash scripts; on macOS or Windows, use <a href="#docker">Docker</a> (or WSL2 on Windows). Start the <b>Backend</b> first, then the <b>Web frontend</b>.</p>
<h4>1. Backend (Linux x86_64, Python 3.10–3.12, ffmpeg/ffprobe; Python 3.11 recommended)</h4>
<pre><code>cd src/backend
python -m venv .venv &amp;&amp; source .venv/bin/activate
python -m pip install --upgrade pip &amp;&amp; python -m pip install -e .
cp .env.example .env</code></pre>
<p><b>Python version note:</b> pinned dependencies in <code>src/backend/pyproject.toml</code> (such as <code>numpy==2.0.2</code>) require <b>Python 3.10–3.12</b> and do not support Python &ge; 3.13. If your default <code>python</code> is 3.13+, create the venv with <code>python3.11 -m venv .venv</code> (or a Python 3.11 conda environment).</p>
<p><b>Important:</b> unlike <code>deploy/.env.example</code>, <code>src/backend/.env.example</code> defaults to local GPU <code>whisperx</code> ASR, <code>EM2MEM_VISUAL_BACKEND=remote</code>, placeholder <code>/path/to/...</code> model paths, and <code>start_online_all_workers.sh</code> pins workers to GPUs 0–3 by default. <b>Edit the matching keys in <code>src/backend/.env</code> — do NOT overwrite the entire file with only the snippet below.</b></p>
<p>For a minimal CPU / API-only run using just <code>pip install -e .</code>, update these keys in <code>src/backend/.env</code>:</p>
<pre><code>OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://your-openai-compatible-endpoint/v1
EM2MEM_MEMORY_MODEL=gpt-4o-mini
EM2MEM_QUERY_RESPOND_MODEL=gpt-4o-mini
EM2MEM_MST_REFINE_MODEL=gpt-4o-mini
EM2MEM_MST_EPISODIC_MODEL=gpt-4o-mini
EM2MEM_VISUAL_BACKEND=mock
# Text embeddings reuse OPENAI_BASE_URL &amp; OPENAI_API_KEY above
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-3-small   # DashScope: text-embedding-v3 / text-embedding-v4
# ASR (optional, Xfyun OST / 录音文件转写极速版): fill credentials and set backend=xfyun,
# EM2MEM_XFYUN_APP_ID=your-app-id
# EM2MEM_XFYUN_API_KEY=your-api-key
# EM2MEM_XFYUN_API_SECRET=your-api-secret
# or disable ASR &amp; skip WhisperX preload to test video/text first:
EM2MEM_SKIP_ASR=1
EM2MEM_STREAM_ASR_ENABLED=0
EM2MEM_AUDIO_ASR_ENABLED=0
EM2MEM_STREAM_ASR_BACKEND=xfyun
EM2MEM_AUDIO_ASR_BACKEND=xfyun
EM2MEM_WHISPERX_PRELOAD=0</code></pre>
<p><b>GPU &amp; port selection:</b> on a single-GPU host or a shared multi-GPU server (e.g. if GPU 0 is busy), override the worker GPU IDs in <code>src/backend/.env</code>: <code>EM2MEM_ASR_CUDA_VISIBLE_DEVICES</code>, <code>EM2MEM_STREAM_ASR_CUDA_VISIBLE_DEVICES</code>, <code>EM2MEM_TEXT_EMBED_CUDA_VISIBLE_DEVICES</code>, and <code>EM2MEM_QUERY_CUDA_VISIBLE_DEVICES</code> (e.g. all <code>0</code> on a single-GPU machine, or free GPU IDs on a shared host). If port <code>8000</code> is occupied, set <code>EM2MEM_API_PORT</code> in <code>src/backend/.env</code> and pass <code>LIGHTMEM_BACKEND_URL=http://127.0.0.1:&lt;port&gt;</code> when starting Vite.</p>
<p>Start the API and workers (both scripts launch background daemons and write logs to <code>src/backend/logs/</code>):</p>
<pre><code>bash scripts/start_api.sh
bash scripts/start_online_all_workers.sh
python -m scripts.monitor_online_pipeline --watch   # healthy workers show status=ready, pid=True, last_error=-
bash scripts/stop_server_and_workers.sh             # stop all</code></pre>
<p>Details: <a href="src/backend/README.md"><code>src/backend/README.md</code></a> and <a href="src/backend/DEPLOYMENT.md"><code>src/backend/DEPLOYMENT.md</code></a>.</p>
<h4>2. Web frontend (Node.js 20+ and npm)</h4>
<pre><code>cd src/clients/web
npm ci
npm run dev</code></pre>
<p>Open the URL Vite prints (default <code>http://localhost:5173</code>). Vite already proxies <code>/api</code> to <code>http://127.0.0.1:8000</code> by default (run <code>LIGHTMEM_BACKEND_URL=http://127.0.0.1:8001 npm run dev</code> to target another backend port).</p>
<p>To call the backend directly without the dev proxy, create <code>src/clients/web/.env.local</code> and ensure <code>EM2MEM_CORS_ORIGINS</code> in <code>src/backend/.env</code> allows <code>http://localhost:5173</code>:</p>
<pre><code>VITE_API_BASE_URL=http://127.0.0.1:8000</code></pre>
<p>Details: <a href="src/clients/web/README.md"><code>src/clients/web/README.md</code></a></p>
</details>

### 📚 Further platform & research guides

- [Platform architecture & harness guide](src/backend/docs/platform_v2.md) — shared session API, EM²Mem Online, StreamHarness, direct model streaming (Gemini Live), and deployment.
- [Memory performance guide (中文)](src/backend/docs/memory_performance.md) — offline benchmarks, cache limits, and extension points.

---

<div id="workspace"></div>

## 🧠 Memory Workspace

An answer is only as good as the memory behind it, so the web UI ships a memory workspace: the same sessions, opened up — so you can see what was stored, fix what is wrong, and move memory in and out.

One Web build serves the four modules on Home and two direct links to memory and replay. See the [Harness and deployment guide](src/backend/docs/platform_v2.md).

> [!TIP]
> **Which page should I open first?**
> - **Live browser camera/mic capture & Q&A:** open **`/#/collect`**.
> - **Upload or replay a saved video:** open **`/history-demo/`**.
> - **Standalone memory archive (graphs, editing, JSON/TXT import/export):** open **`/memories/`**. *(By contrast, **`/#/memory`** shows active Playground sessions side-by-side with the archived catalog.)*
> - **Try built-in samples or compare backends:** open **`/#/playground`**. A **Harness** is simply a pluggable runtime/memory strategy (e.g., `em2mem_online` for LightMem-Ego's three-tier memory pipeline, or direct model streaming such as Gemini Live); the **cockpit** preset in `/#/scenarios` is an optional multi-view simulated driving demo. Note that `mock-vlm` works offline at zero API cost, whereas **Gemini Live** requires `GEMINI_API_KEY` and **StreamHarness** requires the optional external `streamharness` package.

| Page | Use it to |
| :--- | :--- |
| `/#/playground` | Ask about a sample, a camera feed or an observation. Choose the Harness and source independently. Settings opens the model and sampling controls. |
| `/#/memory` | Inspect active Playground sessions and the archived memory catalog. |
| `/#/scenarios` | Follow four recorded examples or simulate a trip in the cockpit. |
| `/#/devices` | Find the Rokid client and browser capture instructions. |
| `/#/collect` | Use EM²Mem live capture, monitor processing and ask questions. |
| `/history-demo/` | Select a saved video or upload one, replay it, inspect answer evidence, and jump to that session's memories. |
| `/memories/` | Browse session memories and graphs, edit 30-second event descriptions, roll back an edit, and import or export text memories. |

- 🗂️ **Every tier in one place** — episodic events, semantic facts, visual records and the long-term `M_lt` catalog, browsable per session; open a 30-second cell to read its caption, transcript, keyframes and timestamps.
- 🕸️ **Walk the graphs** — episodic and semantic graphs as interactive node-link views; click an event, fact or entity to read its description, scene, critical speech, triples and first/last-seen time, with the evidence that links the two graphs.
- ✏️ **Correct memory in place** — edit a 30-second episodic record and save; coarser summaries, semantic memories, graphs and retrieval indexes regenerate, and the latest supported edit can be rolled back.
- 🏷️ **Rename sessions** — retitle a session without touching the media behind it when the connected backend supports title updates.
- 📦 **Export and import** — export individual records from the published memory version, or import a `.json` / `.txt` memory file (≤ 10 MiB, up to 1000 records) into a new session and follow the build task through to a ready query service. JSON transfers text and structured annotations; media files are not included.
- 🎞️ **Upload a video, then ask** — drop in an MP4/MOV/WebM/MKV/AVI clip (≤ 95 MiB), let the backend build its full memory offline, then replay it and ask. The whole stack, tested without the glasses.
- 🎨 **Reads the way you like** — light and dark themes, English or 中文, and three text sizes, remembered per browser on every page.

> [!NOTE]
> Administrator mode unlocks editing controls in the browser tab (default local code: `lightmem-admin`, configurable via `window.__LIGHTMEM_ADMIN_CODE__`). Backend editability, version, and idempotency checks still apply.

<div align="center">
  <img src="./figs/web_memory_studio.jpg" width="95%" alt="Memory Studio: global M_lt catalog listing sessions with M_lt, episodic, semantic and visual versions, active Playground sessions switcher, and Import Memory entry">
</div>

*Memory Studio (`/#/memory`): inspect active Playground sessions alongside the global `M_lt` catalog, import text memories, and open any session's `M_lt`, episodic, semantic and visual versions.*

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/graph_visualize_dark.png">
    <img src="./figs/graph_visualize.png" width="100%" alt="The episodic graph laid out as an event timeline with entities expanded, beside the semantic graph of facts with support-weighted edges">
  </picture>
</div>

*Both graphs at once. The episodic graph lays a session out as an event timeline, and selecting an event expands its entities; the semantic graph holds the stable facts, with edge width showing how much evidence supports each relation.*

<table align="center">
  <tr>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="./figs/episodic_dark.png"><img src="./figs/episodic.png" width="100%" alt="An episodic event opened to its description, visual summary, scene and visual objects"></picture>
      <br><b>Open any event</b><br>Description, visual summary, scene,<br>and the objects it contains
    </td>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="./figs/graph_dark.png"><img src="./figs/graph.png" width="100%" alt="Session memory records with per-tier counts, readiness tags and a JSON export button"></picture>
      <br><b>Read the records</b><br>Per-tier counts, readiness,<br>and one-click JSON export
    </td>
  </tr>
</table>
**Replay and upload.** Saved-video playback preserves its position and question
history. For a new video upload, wait for the full-video memory and retrieval
indexes to finish, then replay and ask. Questions use the session's generated
memories independently of playback position; include a time range in the question
when needed. Live capture continues to use the input received so far.

**Memory and evidence updates.** The backend retains `M_cur`, `M_st`, `M_lt`, and
the interaction cache. Short-term retrieval can combine lexical and text-vector
search; queries carry time constraints and follow-up context; event narratives
are preserved before optional detail text; image evidence carries capture times
and source metadata. Versioned snapshots keep queries on a published memory state
while an update is being prepared.

See the [frontend guide](src/clients/web/README.md) for page workflows and deployment,
the [backend guide](src/backend/README.md) for configuration, and the
[import/export contract](src/backend/docs/memory_import_export.md) for file formats
and task states.

---

<div id="architecture"></div>

## 🏗️ How It Works

<div align="center">
  <img src="./figs/system_design.png" width="90%" alt="LightMem-Ego system design">
</div>

```text
Rokid AI Glasses ─┐
                  ├─► Stream API ─► M_cur ─► M_st ─► M_lt ─► Retrieval ─► Answer + Evidence
Browser (web) ────┘                 current  short   long
```

| Memory tier | Scope | Example |
| :--- | :--- | :--- |
| **`M_cur`** current memory | The ongoing scene, updated as frames arrive | "What am I looking at?" |
| **`M_st`** short-term memory | Recent micro-events, actions, and conversations | "What did she just tell me?" |
| **`M_lt`** long-term memory | Consolidated episodes, routines, preferences, semantic facts | "What do I usually do on Fridays?" |

The backend divides each session into short event anchors and stores multimodal evidence per anchor. The long-term tier (`M_lt`) is built by **EM²Mem**, our event-centric multimodal memory framework (EMNLP 2026 Findings, [arXiv:2609.00551](https://arxiv.org/abs/2609.00551)): events are the retrieval unit, and episodic and semantic graphs link them across a session. At query time the system retrieves aligned event-level evidence — captions, transcripts, frames, timestamps — instead of reconstructing context at inference.

<div align="center">
  <img src="./figs/em2mem_architecture.png" width="100%" alt="EM²Mem architecture: event-centric memory schema, event-linked graph construction, and lightweight retrieval">
</div>

*EM²Mem in one picture. A video is segmented into 30-second event anchors, and each anchor becomes a memory cell holding dense captions, transcripts, keyframes, and metadata. Episodic and semantic graphs link those cells, and retrieval reads grounded evidence from them instead of re-aligning raw fragments at query time.*

### 🧩 Refactored Pluggable Platform Architecture

Our architectural refactor turns LightMem-Ego from a single-pipeline memory app into a modular, pluggable multimodal agent platform:

```text
Clients (Rokid Glasses / Web / Video / CUA MCP)
    ─► Unified Protocols & Ingress   (src/protocols/, ingress/)
    ─► Session Services & Registries (services/, registries/, configs/)
    ─► Pluggable Agent Harness       (em2mem_online | api_stream | external entry-point plugins)
    ─► Model Backbones               (OpenAI-compatible VLMs / local vLLM / Gemini Live)
    ─► Unified Events & Memory Workspace
```

- **Reproduce & integrate other papers without rebuilding an app:** implement the Python `Harness` contract ([`src/backend/contracts/harness.py`](src/backend/contracts/harness.py)), or register an external package via `[project.entry-points."lightmem_ego.harnesses"]`, to reuse live camera/glasses capture, video replay, unified observation ingress, SSE/WebSocket streaming, and the memory UI directly.
- **Fair, side-by-side evaluation in Playground:** independently select **Agent Harness**, **Input Source**, and **Model** on the exact same video or live feed, while the UI dynamically adapts controls and capability badges from `GET /v2/capabilities`.
- **Config-driven model & profile registry:** register new OpenAI-compatible VLMs, local vLLM servers, or native streaming models in [`configs/models/default_models.yaml`](configs/models/default_models.yaml) and [`configs/profiles/`](configs/profiles/) without changing routing or frontend code.

<div align="center">
  <img src="./figs/web_playground.jpg" width="95%" alt="LightMem-Ego Playground UI with independent Agent Harness, Input Source, and Model selectors plus dynamic capability badges">
</div>

*The Playground workspace: switch Agent Harness, Input Source, and Model independently on the same video or live stream, with dynamic capability badges (`Visual understanding`, `Memory QA`, `Event retrieval`, `Memory editing`) driven by the selected backend.*

See [`src/backend/docs/platform_v2.md`](src/backend/docs/platform_v2.md) for the full extension contract, plugin entry-points, and API reference.

---

<div id="results"></div>

## 📊 Results

### End-to-end system — LightMem-Ego

> [!NOTE]
> These numbers come from a small, intentionally balanced set — **27 queries (nine per scenario) over five everyday-life videos, about 45.7 minutes of footage** — collected with the **phone and glasses client profiles used in the paper**. In the open-source release the phone client is the web frontend running in a **mobile browser**, capturing from the phone's own camera and microphone — a native app is on the [roadmap](#roadmap). It measures the current prototype rather than a public leaderboard. Reported in the [LightMem-Ego paper](https://arxiv.org/abs/2607.11487).

**Retrieval accuracy** — Recall@k over the retrieved memory entries, with MRR for the first relevant hit:

| Scenario | R@1 | R@3 | R@5 | MRR |
| :--- | :---: | :---: | :---: | :---: |
| Object finding | 22.2 | 66.7 | 77.8 | 0.454 |
| Conversation recall | 44.4 | 55.6 | 55.6 | 0.481 |
| Life summarization | 88.9 | 100.0 | 100.0 | 0.944 |
| **Overall** | **51.9** | **74.1** | **77.8** | **0.627** |

**Answer accuracy** — experience QA over daily scenarios:

| Scenario | LLM-Judge | Human |
| :--- | :---: | :---: |
| Object finding | 44.4 | 55.6 |
| Conversation recall | 33.3 | 33.3 |
| Life summarization | 77.8 | 77.8 |
| **Overall** | **51.9** | **55.6** |

**Latency** — P50 / P90 across two client profiles:

| Stage | Phone P50 | Phone P90 | Glasses P50 | Glasses P90 |
| :--- | :---: | :---: | :---: | :---: |
| *Short-term memory QA* | | | | |
| Retrieval | 76 ms | 131 ms | 44 ms | 87 ms |
| Time to first token | 532 ms | 643 ms | 423 ms | 494 ms |
| Answer generation | 6.13 s | 10.11 s | 6.81 s | 9.14 s |
| **End-to-end** | **6.42 s** | **10.34 s** | **6.95 s** | **9.31 s** |
| *Long-term memory QA* | | | | |
| Retrieval | 2.99 s | 3.84 s | 3.06 s | 3.44 s |
| Time to first token | 4.64 s | 5.44 s | 4.74 s | 5.07 s |
| Answer generation | 5.78 s | 9.56 s | 4.37 s | 9.16 s |
| **End-to-end** | **10.57 s** | **13.93 s** | **8.61 s** | **13.60 s** |

*Glasses columns are the glasses-style client profile. Short-term queries stay near-interactive; long-term ones trade latency for temporal coverage.*

### Long-term memory engine — EM²Mem

The long-term tier (`M_lt`) is built by EM²Mem. Average accuracy (%) across three long-video and egocentric benchmarks, as reported in the EM²Mem paper:

| Method | EgoLifeQA | Ego-R1 Bench | Video-MME (L) |
| :--- | :---: | :---: | :---: |
| GPT-5 | 48.6 | 46.3 | 74.3 |
| HippoRAG | 59.6 | 56.0 | 52.1 |
| M3-Agent | 53.5 | 52.0 | 55.3 |
| Ego-R1 | 53.0 | 52.0 | 42.7 |
| WorldMM | 65.6 | 65.3 | 76.6 |
| **EM²Mem** | **66.0** | **67.7** | **76.8** |

Against the strongest baseline (WorldMM, reproduced under the same evaluation setting):

| Metric | EM²Mem | WorldMM | Gain |
| :--- | :---: | :---: | :---: |
| Avg. latency per query | **98.21 s** | 459.00 s | 4.67× faster |
| Wall-clock evaluation time | **6,138 s** | 229,502 s | 37.4× faster |
| Total tokens | **15.27M** | 42.03M | 63.7% fewer |

EM²Mem moves multimodal alignment and graph organization into offline memory construction, so inference reads from pre-built event-indexed memory cells instead of re-aligning isolated fragments. Full per-category tables are in the [EM²Mem research README](research/em2mem/README.md#reported-results); the online backend details are in the [backend README](src/backend/README.md#results).

---

<div id="comparison"></div>

## 🆚 How It Compares

Representative commercial assistants, text-based memory systems, and egocentric multimodal assistants. This compares publicly described capabilities rather than measured performance.

| System | Platform & input | Real-time A/V stream | Current / short-term MM memory | Long-term episodic | Long-term semantic | Timestamped evidence |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| ChatGPT Memory | Text chat | — | — | — | Partial | — |
| Mem0-style memory | Text and agent memory | — | Partial | — | ✓ | Partial |
| Memories.ai | Video archives and visual memory | Partial | Partial | ✓ | Partial | Partial |
| Gemini Live | Phone | ✓ | Partial | — | — | — |
| Ray-Ban Meta AI Glasses | Glasses | Partial | Partial | — | — | — |
| Vinci | Phone or wearable camera | ✓ | ✓ | Partial | Partial | Partial |
| VisualClaw | Streaming video with agent workspace | Partial | Partial | — | Partial | Partial |
| VisionClaw | Smart glasses | ✓ | Partial | — | — | Partial |
| Egocentric Co-Pilot | Smart glasses with web agents | ✓ | ✓ | Partial | Partial | Partial |
| EgoButler | AI-glasses egocentric video and audio | Partial | Partial | Partial | Partial | ✓ |
| **LightMem-Ego** | **Phone and glasses-style client** | **✓** | **✓** | **✓** | **✓** | **✓** |

**✓** implemented as an explicit first-class component · **Partial** limited, implicit, offline, session-level, or modality-restricted · **—** not explicitly supported or not publicly described. Adapted from the [LightMem-Ego paper](https://arxiv.org/abs/2607.11487). *Phone was the paper's evaluation client — the open-source clients are the browser frontend and the Rokid AI Glasses app.*

---

<div id="repository-layout"></div>

## 📦 Repository Layout

| Path | What's inside | Docs |
| :--- | :--- | :--- |
| [`configs/`](configs/) | Declarative model, harness, device, and profile registries (`models/`, `harnesses/`, `devices/`, `profiles/`, `app.yaml`) | [`default_models.yaml`](configs/models/default_models.yaml) |
| [`src/protocols/`](src/protocols/) | Cross-client observation, session, and event protocol schemas | — |
| [`src/backend/`](src/backend/) | Modular FastAPI platform service (`api/`, `ingress/`, `services/`, `registries/`, `contracts/`, `harnesses/`, `storage/`) and EM²Mem Online workers | [README](src/backend/README.md) · [Platform guide](src/backend/docs/platform_v2.md) |
| [`src/clients/web/`](src/clients/web/) | Web platform UI (Home, Playground, Memory Studio, Scenarios, Devices, replay/uploads, graphs, editing, import/export) | [README](src/clients/web/README.md) |
| [`src/clients/glasses/rokid/`](src/clients/glasses/rokid/) | Android app for Rokid AI Glasses (Kotlin, Jetpack Compose, CameraX) | [README](src/clients/glasses/rokid/README.md) |
| [`src/mcp/`](src/mcp/) | CUA MCP server (`lightmem_mcp`), `DesktopCaptureBridge`, client configs, and cross-task demos | [README](src/mcp/README.md) |
| [`research/em2mem/`](research/em2mem/) | Offline EM²Mem research implementation, preprocessing, and evaluation code | [README](research/em2mem/README.md) |
| [`compose.yaml`](compose.yaml), [`deploy/`](deploy/) | Docker Compose stack and deployment notes | [DOCKER.md](deploy/DOCKER.md) |

---

<div id="roadmap"></div>

## 🗺️ Roadmap

- [x] Memory workspace — browse every memory tier per session, inspect the episodic and semantic graphs, edit records with rollback, rename sessions, and import or export memory.
- [x] Light and dark themes, English or 中文, and three text sizes across the web UI.
- [x] Video upload and replay, so the whole pipeline can be tested without the glasses.
- [x] Pluggable ASR, VLM, and embedding backends beyond the current defaults.
- [x] Release the end-to-end evaluation dataset and reproducibility scripts ([artifacts on Google Drive](https://drive.google.com/drive/folders/1YZCp8O7Sje-kh3mFpcwnzz19x0tUvELD)).
- [x] CUA MCP server (`src/mcp/`) — exposes 8 memory tools (`stdio` / `streamable-http`) with workspace isolation, semantic routine recall, and signed visual evidence frames for desktop agents.
- [ ] Ship a native phone app — today the phone client is the web frontend in a mobile browser.

---

<div id="citation"></div>

## 📄 Citation

If you find LightMem-Ego useful, please cite our paper:

```bibtex
@article{chen2026lightmemego,
  title={LightMem-Ego: Your AI Memory for Everyday Life},
  author={Chen, Yijun and Xiao, Boyi and Zhao, Yixian and Xia, Haoting and Xu, Buqiang and Fang, Jizhan and Li, Yanya and Zheng, Yaqi and Wang, Xuehai and Xue, Zirui and others},
  journal={arXiv preprint arXiv:2607.11487},
  year={2026}
}
```

The long-term memory tier (`M_lt`) of the backend is built by **EM²Mem**, which has been accepted to **EMNLP 2026 Findings**. Please cite it as well when you use that module:

```bibtex
@article{chen2026em2mem,
  title={EM$^{2}$Mem: Event-Centric Multimodal Memory for Large Language Models},
  author={Chen, Yijun and Zheng, Yaqi and Li, Yanya and Xiao, Boyi and Xu, Buqiang and Qiao, Shuofei and Fang, Jizhan and Deng, Xinle and Yao, Yunzhi and Wang, Xuehai and others},
  journal={arXiv preprint arXiv:2609.00551},
  year={2026}
}
```

---

<div id="related-works"></div>

## 🔗 Related Projects

This repository belongs to the ZJUNLP **LightMem** series, which targets context bloat, excessive token consumption, and low cache utilization in long-running LLM agents:

- [LightMem](https://github.com/zjunlp/LightMem) — a lightweight and efficient memory management framework for LLMs and AI agents
- [LightRSI](https://github.com/zjunlp/LightRSI) — a modular framework for recursive improvement in long-horizon LLM agents
- [EM²Mem](https://arxiv.org/abs/2609.00551) **(EMNLP 2026 Findings)** — event-centric multimodal memory for long-video QA, and the long-term memory engine behind this system ([code overview](https://github.com/zjunlp/LightMem/blob/main/EM2Mem.md))

---

<div id="acknowledgements"></div>

## 🙏 Acknowledgements

LightMem-Ego builds on the broader line of work on memory-augmented agents, egocentric multimodal understanding, and wearable AI assistants. We thank all contributors and collaborators who helped develop the system.

---

<div id="license"></div>

## ⚖️ License

Released under the [MIT License](LICENSE).

---

<div id="privacy"></div>

## 🔐 Privacy

LightMem-Ego processes camera frames, microphone audio, transcripts, and generated memories. It is released for research and demonstration; a production deployment needs HTTPS, access control, encryption at rest, a data retention/deletion policy, and explicit user consent. Runtime media and memory are written to local, Git-ignored directories.

---

<div id="star-history"></div>

## ⭐ Star History

<p align="center">
  <a href="https://github.com/zjunlp/LightMem-Ego"><img src="https://img.shields.io/github/stars/zjunlp/LightMem-Ego?style=social" alt="GitHub Stars"></a>
</p>

<div align="center">
  <a href="https://star-history.com/#zjunlp/LightMem-Ego&Date"><img src="https://api.star-history.com/svg?repos=zjunlp/LightMem-Ego&type=Date" width="70%" alt="Star history chart"></a>
</div>
