<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/hero_lockup_omni_v3_dark.png">
    <img src="./figs/hero_lockup_omni_v3.png" width="100%" alt="LightMem-Omni: Your AI Memory for Everyday Life">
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
  <a href="https://github.com/zjunlp/LightMem-Omni/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="#quick-start"><b>🚀 Quick Start</b></a> &nbsp;·&nbsp;
  <a href="#documentation"><b>📚 Documentation</b></a> &nbsp;·&nbsp;
  <a href="#mcp-server"><b>🔌 CUA MCP Server</b></a> &nbsp;·&nbsp;
  <a href="research/README.md"><b>🔬 Research &amp; Results</b></a> &nbsp;·&nbsp;
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><b>🎬 Watch the Demo</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk"><b>📱 Glasses APK</b></a>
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
  <b>LightMem-Omni</b> (formerly <b>LightMem-Ego</b>) is the end-to-end system; its long-term tier (<code>M_lt</code>) is powered by <a href="https://arxiv.org/abs/2609.00551"><b>EM²Mem</b></a> (EMNLP 2026 Findings), part of the ZJUNLP <a href="https://github.com/zjunlp/LightMem">LightMem</a> project family.
</p>

---

<div id="documentation"></div>

## 📚 Documentation

Navigate directly to the guide you need:

| Topic | Guide | What's inside |
| :--- | :--- | :--- |
| **Quick Start & Deployment** | [Quick Start](#quick-start) · [Docker Guide](deploy/DOCKER.md) | Minimal CPU Docker setup, verification, source build, optional visual retrieval & local Qwen3.5-9B |
| **CUA MCP Server** | [Overview](#mcp-server) · [`src/mcp/README.md`](src/mcp/README.md) | Persistent, visually verifiable cross-task memory for desktop Computer-Using Agents |
| **Scenarios** | [Rokid AI Glasses](docs/scenarios/glasses.md) | Hardware APK / source build, controls, and web companion mode for glasses |
| **Memory Management** | [Memory Workspace](docs/memory_workspace.md) · [Import / Export](src/backend/docs/memory_import_export.md) | Web UI routes, episodic/semantic graphs, versioned editing & rollback, JSON/TXT import/export |
| **Research & Benchmarks** | [Research Overview](research/README.md) · [EM²Mem](research/em2mem/README.md) · [StreamHarness](research/streamharness/README.md) | System design, EM²Mem architecture figure, pluggable platform, experimental results, comparison table, reproduction |
| **Platform & Developer Docs** | [Platform v2 & Harnesses](src/backend/docs/platform_v2.md) · [Backend](src/backend/README.md) · [Web Frontend](src/clients/web/README.md) | Unified session API, Harness plugins, backend config, frontend workflows |

---

<div id="news"></div>

## 📢 News

- **[2026-12]** 🔌 **CUA MCP Server** — adds persistent, visually verifiable cross-task long-term memory for desktop Computer-Using Agents. See the [MCP guide](src/mcp/README.md).
- **[2026-12]** 🧩 **Modular Platform Refactor** — refactors the system into a pluggable multi-harness platform with a redesigned Web **Playground** where you can switch agent harnesses, input sources, and models independently. See the [platform guide](src/backend/docs/platform_v2.md).
- **[2026-11]** 🎉🎉🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) has been accepted to **AAAI 2027 Demo**!
- **[2026-11]** 🖥️ The web workspace adds **saved-video replay and uploads**, a standalone **memory browser**, administrator-gated **editing**, and JSON/TXT **memory import** and JSON **export**. Online **memory updates** refine retrieval, timestamped **evidence selection**, and versioned publication. See the [Memory Workspace guide](docs/memory_workspace.md), [frontend guide](src/clients/web/README.md), and [backend update notes](src/backend/docs/online_memory_upgrade.md).
- **[2026-09]** ✨ **Multi-session** support, online memory **editing**, and streaming answers land in the backend and web UI.
- **[2026-08]** 🎉🎉🎉 [**EM²Mem: Event-Centric Multimodal Memory for Large Language Models**](https://arxiv.org/abs/2609.00551) — the long-term memory engine behind this backend — has been accepted to **EMNLP 2026 Findings**!
- **[2026-07-13]** 📄 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) is released on arXiv.
- **[2026-07]** 📦 **v1.0.0 released** — [download the Rokid AI Glass APK](https://github.com/zjunlp/LightMem-Omni/releases/tag/v1.0.0) and reproduce the full stack with [Docker](https://github.com/zjunlp/LightMem-Omni/blob/main/deploy/DOCKER.md).
- **[2026-05]** 🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://github.com/zjunlp/LightMem-Omni) is open-sourced.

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

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/feature_strip_v2_dark.png">
    <img src="./figs/feature_strip_v2.png" width="100%" alt="Runs on glasses and phones; self-hostable; timestamped evidence; three-tier memory">
  </picture>
</div>

<p align="center">
  See more screenshots in the <a href="docs/scenarios/glasses.md"><b>Rokid AI Glasses guide</b></a> and the <a href="docs/memory_workspace.md"><b>Memory Workspace guide</b></a>.
</p>

<h5 align="center">⭐ If LightMem-Omni is useful to you, a star helps more people find it.</h5>

---

<div id="why"></div>

## 🎯 Why LightMem-Omni

- 🎥 **Always-on egocentric capture** — streams first-person camera frames and microphone audio from Rokid AI Glasses or a phone.
- 🧠 **Three-tier memory** — a rolling *current* memory, *short-term* micro-events, and consolidated *long-term* episodes, routines, and preferences.
- ⏱️ **Aligned multimodal timeline** — within each session, frames, audio chunks, ASR transcripts, and metadata share one unified timeline, with full multi-session support.
- 🔍 **Memory-grounded answers** — every answer ships with the timestamped visual and transcript evidence behind it.
- 🖥️ **Video and memory workspace** — replay saved videos, upload new ones, inspect memory graphs, and edit event descriptions with versioning and rollback. The pages share Chinese/English, light/dark themes, and font-size preferences. See [Memory Workspace](docs/memory_workspace.md).
- 📂 **Portable text memories** — import JSON/TXT into a new queryable session and export individual memory records as JSON.
- 👓 **Glasses and web, one session** — start capture on the glasses, keep asking from the web page in the same live session.
- 🧩 **Pluggable multi-harness platform** — decouples input sources (glasses, browser, videos), agent harnesses, and model backbones so researchers can plug in new memory algorithms or reproduce other papers without rebuilding capture, replay, or UI infrastructure.
- 🔌 **MCP server for Computer-Using Agents (CUAs)** — ships a lightweight Model Context Protocol (`stdio` / `streamable-http`) server (`src/mcp/`) that gives desktop agents (`cua-driver`, `trycua/cua`, OpenSky, and generic MCP clients) persistent, workspace-isolated, visually verifiable long-term memory. See [CUA MCP Server](#mcp-server).
- 🔒 **Privacy-first & self-hostable** — all captured media, transcripts, and memories stay on your own machine (`docker compose up --build`), and pointing `OPENAI_BASE_URL`, embeddings, and WhisperX ASR to local models enables a fully offline, zero-cloud-egress deployment. See [Privacy](#privacy) for production hardening.

Text memory systems only know what you typed, live assistants only know the current scene, and video systems only let you search afterwards. LightMem-Omni covers all three — the system-by-system table is in [How It Compares](research/README.md#comparison).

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

- **Run the interactive LightMem-Omni system**: follow [Docker](#docker) (recommended) or [Building from source](#building-from-source) below.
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
| 👓 **[Rokid glasses](docs/scenarios/glasses.md)** | demo APK, or rebuild from source for self-hosted backend | hands-free capture, HUD answers | no |
| 🔌 **[CUA MCP server](#mcp-server)** | `src/mcp` + any backend above | cross-task memory tools for desktop CUA clients | no |

> [!NOTE]
> Visual retrieval, local Qwen, Rokid glasses, and the CUA MCP server are all **independent add-ons**, not requirements. The plain Docker setup is what we run day to day — add visual retrieval when caption and transcript evidence is not enough, local Qwen when a remote API feels slow, and the MCP server to attach long-term memory to desktop agents.

<div id="docker"></div>

### 🐳 Docker (recommended)

Requires Docker Engine and **Docker Compose v2** (use `docker compose`, not legacy `docker-compose` v1).

```bash
git clone https://github.com/zjunlp/LightMem-Omni.git
cd LightMem-Omni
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

### 📚 Further guides

- [Rokid AI Glasses scenario guide](docs/scenarios/glasses.md) — APK install, self-hosted rebuild, controls, and web companion mode.
- [Memory Workspace guide](docs/memory_workspace.md) — web pages, interactive graphs, editing/rollback, and import/export.
- [Research overview](research/README.md) — EM²Mem architecture, pluggable platform, experimental results, and comparison table.
- [Platform architecture & harness guide](src/backend/docs/platform_v2.md) — shared session API, EM²Mem Online, StreamHarness, direct model streaming (Gemini Live), and deployment.
- [Memory performance guide (中文)](src/backend/docs/memory_performance.md) — offline benchmarks, cache limits, and extension points.

---

<div id="mcp-server"></div>

## 🔌 CUA MCP Server (for Desktop Agents)

Connect any MCP-compatible Computer-Using Agent (`QwenLM/open-computer-use` / `cua-driver`, `trycua/cua`, OpenSky, or generic MCP clients) to LightMem-Omni's persistent, workspace-isolated multimodal memory (`M_cur → M_st → M_lt`). Beyond recording CUA action trajectories across tasks, `lightmem_mcp` bridges egocentric and screen experiences (including glasses/web sessions) into desktop agents—surfacing recurring habits from the semantic graph (`get_semantic_routines`) and returning verifiable original screenshots on demand via signed, session-scoped `evidence_refs` (`get_evidence_frames`). High-frequency desktop screenshots bypass MCP over HTTP multipart via `DesktopCaptureBridge` (`POST /v2/sessions/{sid}/frames`), keeping the MCP channel lightweight (`stdio` or `streamable-http`).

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
<p>Add <code>lightmem-omni</code> to your MCP client configuration (see <a href="src/mcp/examples/mcp_client_configs/qwen_open_computer_use.json"><code>qwen_open_computer_use.json</code></a> for a full dual-MCP config with <code>cua-driver</code>):</p>
<pre><code>{
  "mcpServers": {
    "lightmem-omni": {
      "command": "python",
      "args": ["-m", "lightmem_mcp", "--transport", "stdio"],
      "env": {
        "PYTHONPATH": "/path/to/LightMem-Omni/src/mcp",
        "LIGHTMEM_BASE_URL": "http://127.0.0.1:8000",
        "LIGHTMEM_WORKSPACE_ID": "desktop_default"
      }
    }
  }
}</code></pre>
</details>

Client configs, dual-MCP demos, OpenSky sidecar, and deterministic cross-task trajectory replay benchmark: [`src/mcp/README.md`](src/mcp/README.md).

---

<div id="repository-layout"></div>

## 📦 Repository Layout

| Path | What's inside | Docs |
| :--- | :--- | :--- |
| [`docs/`](docs/) | Feature & scenario guides (Memory Workspace, Rokid AI Glasses) | [Memory Workspace](docs/memory_workspace.md) · [Glasses](docs/scenarios/glasses.md) |
| [`research/`](research/) | Academic overview, architecture & results, offline EM²Mem benchmarks, and StreamHarness reproduction | [Overview](research/README.md) · [EM²Mem](research/em2mem/README.md) · [StreamHarness](research/streamharness/README.md) |
| [`configs/`](configs/) | Declarative model, harness, device, and profile registries (`models/`, `harnesses/`, `devices/`, `profiles/`, `app.yaml`) | [`default_models.yaml`](configs/models/default_models.yaml) |
| [`src/protocols/`](src/protocols/) | Cross-client observation, session, and event protocol schemas | [README](src/protocols/README.md) |
| [`src/backend/`](src/backend/) | Modular FastAPI platform service (`api/`, `ingress/`, `services/`, `registries/`, `contracts/`, `harnesses/`, `storage/`) and EM²Mem Online workers | [README](src/backend/README.md) · [Platform guide](src/backend/docs/platform_v2.md) |
| [`src/clients/web/`](src/clients/web/) | Web platform UI (Home, Playground, Memory Studio, Scenarios, Devices, replay/uploads, graphs, editing, import/export) | [README](src/clients/web/README.md) |
| [`src/clients/glasses/rokid/`](src/clients/glasses/rokid/) | Android app for Rokid AI Glasses (Kotlin, Jetpack Compose, CameraX) | [README](src/clients/glasses/rokid/README.md) |
| [`src/mcp/`](src/mcp/) | CUA MCP server (`lightmem_mcp`), `DesktopCaptureBridge`, client configs, and cross-task demos | [README](src/mcp/README.md) |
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

If you find LightMem-Omni useful, please cite our paper:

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

LightMem-Omni builds on the broader line of work on memory-augmented agents, egocentric multimodal understanding, and wearable AI assistants. We thank all contributors and collaborators who helped develop the system.

---

<div id="license"></div>

## ⚖️ License

Released under the [MIT License](LICENSE).

---

<div id="privacy"></div>

## 🔐 Privacy

LightMem-Omni processes camera frames, microphone audio, transcripts, and generated memories. It is released for research and demonstration; a production deployment needs HTTPS, access control, encryption at rest, a data retention/deletion policy, and explicit user consent. Runtime media and memory are written to local, Git-ignored directories.

---

<div id="star-history"></div>

## ⭐ Star History

<p align="center">
  <a href="https://github.com/zjunlp/LightMem-Omni"><img src="https://img.shields.io/github/stars/zjunlp/LightMem-Omni?style=social" alt="GitHub Stars"></a>
</p>

<div align="center">
  <a href="https://star-history.com/#zjunlp/LightMem-Omni&Date"><img src="https://api.star-history.com/svg?repos=zjunlp/LightMem-Omni&type=Date" width="70%" alt="Star history chart"></a>
</div>
