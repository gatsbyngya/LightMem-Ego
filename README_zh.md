<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/hero_lockup_omni_v2_dark.png">
    <img src="./figs/hero_lockup_omni_v2.png" width="100%" alt="LightMem-Omni：面向日常生活的 AI 记忆系统">
  </picture>
</div>

<p align="center">
  <b>面向智能眼镜、手机与桌面智能体（MCP）的开源、可自托管多模态记忆系统。</b>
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
  <a href="#quick-start"><b>🚀 快速开始</b></a> &nbsp;·&nbsp;
  <a href="#documentation"><b>📚 文档导航</b></a> &nbsp;·&nbsp;
  <a href="#mcp-server"><b>🔌 CUA MCP Server</b></a> &nbsp;·&nbsp;
  <a href="research/README_zh.md"><b>🔬 科研与结果</b></a> &nbsp;·&nbsp;
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><b>🎬 观看演示视频</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk"><b>📱 眼镜 APK</b></a>
</p>

<p align="center">
  <a href="README.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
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
  <b>LightMem-Omni</b>（原名 <b>LightMem-Ego</b>）是端到端系统；其长期记忆层（<code>M_lt</code>）由 <a href="https://arxiv.org/abs/2609.00551"><b>EM²Mem</b></a>（EMNLP 2026 Findings）驱动，隶属于 ZJUNLP <a href="https://github.com/zjunlp/LightMem">LightMem</a> 项目系列。
</p>

---

<div id="documentation"></div>

## 📚 文档导航

按需跳转至对应专题文档：

| 主题 | 文档链接 | 内容简介 |
| :--- | :--- | :--- |
| **快速开始与部署** | [快速开始](#quick-start) · [Docker 指南](deploy/DOCKER_zh.md) | 最小化 CPU Docker 部署、验证步骤、源码构建、可选视觉检索与本地 Qwen3.5-9B |
| **CUA MCP Server** | [简介与配置](#mcp-server) · [`src/mcp/README.md`](src/mcp/README.md) | 为桌面操作智能体（CUA）提供跨任务、视觉可核验的长期记忆 |
| **应用场景指南** | [Rokid AI 眼镜](docs/scenarios/glasses_zh.md) | 眼镜端 APK/源码编译、按键操作与网页协同模式 |
| **记忆管理** | [记忆工作台](docs/memory_workspace_zh.md) · [导入导出契约](src/backend/docs/memory_import_export.md) | Web 页面导航、情景/语义图谱、版本化编辑回滚、JSON/TXT 导入导出 |
| **科研与评测基准** | [科研概览](research/README_zh.md) · [EM²Mem](research/em2mem/README.md) · [StreamHarness](research/streamharness/README.md) | 系统设计、EM²Mem 架构图、可插拔平台架构、实验结果、系统对比表与离线复现 |
| **平台与开发文档** | [平台 v2 与 Harness](src/backend/docs/platform_v2_zh.md) · [后端](src/backend/README.md) · [Web 前端](src/clients/web/README.md) | 统一会话 API、Harness 插件契约、后端配置与前端页面流程 |

---

<div id="news"></div>

## 📢 最新动态

- **[2026-12]** 🔌 **CUA MCP Server** — 为桌面操作智能体新增跨任务、视觉可核验的长期记忆能力。详见 [MCP 文档](src/mcp/README.md)。
- **[2026-12]** 🧩 **模块化平台重构** — 将系统重构为可插拔多 Harness 研究平台，并推出全新 Web **Playground**，支持独立切换 Agent Harness、输入源与模型。详见[平台指南](src/backend/docs/platform_v2_zh.md)。
- **[2026-11]** 🎉🎉🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) 被 **AAAI 2027 Demo** 录用！
- **[2026-11]** 🖥️ Web 工作台新增**已保存视频回放与上传**、独立**记忆浏览器**、管理员门控**编辑**以及 JSON/TXT **记忆导入**与 JSON **导出**。在线**记忆更新**优化了检索、带时间戳的**证据选择**与版本化发布。详见[记忆工作台指南](docs/memory_workspace_zh.md)、[前端指南](src/clients/web/README.md)与[后端更新说明](src/backend/docs/online_memory_upgrade.md)。
- **[2026-09]** ✨ 后端与 Web UI 新增**多会话**支持、在线记忆**编辑**与流式回答。
- **[2026-08]** 🎉🎉🎉 后端长期记忆引擎 [**EM²Mem: Event-Centric Multimodal Memory for Large Language Models**](https://arxiv.org/abs/2609.00551) 被 **EMNLP 2026 Findings** 录用！
- **[2026-07-13]** 📄 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) 发布于 arXiv。
- **[2026-07]** 📦 **v1.0.0 发布** — [下载 Rokid AI 眼镜 APK](https://github.com/zjunlp/LightMem-Omni/releases/tag/v1.0.0)，并使用 [Docker](https://github.com/zjunlp/LightMem-Omni/blob/main/deploy/DOCKER_zh.md) 复现完整服务栈。
- **[2026-05]** 🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://github.com/zjunlp/LightMem-Omni) 正式开源。

---

<div id="demo"></div>

## 🎬 效果演示

在日常生活中直接向眼镜提问，即可获得基于你实际所见、所闻的回答。不方便说话时，也可以在网页端加入同一个实时会话打字提问。

<p align="center">
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><img src="./figs/demo_v2.gif" width="85%" alt="眼镜录制；用户询问塑料瓶放在哪里；回答附带时间戳证据"></a>
</p>

<div align="center">
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/demo_caption_v3_dark.png"><img src="./figs/demo_caption_v3.png" width="81%" alt="在眼镜上提问，在 HUD 上获取基于记忆的回答——观看完整演示。"></picture></a>
</div>

<p align="center">
  <a href="https://www.youtube.com/watch?v=BZuIxn00xlc"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/watch_youtube_dark.png"><img src="./figs/watch_youtube.png" height="34" alt="在 YouTube 上观看完整演示"></picture></a>
  &nbsp;&nbsp;<a href="https://www.bilibili.com/video/BV1oANw62EA3/"><picture><source media="(prefers-color-scheme: dark)" srcset="./figs/watch_bilibili_dark.png"><img src="./figs/watch_bilibili.png" height="34" alt="在 Bilibili 上观看完整演示"></picture></a>
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/feature_strip_v2_dark.png">
    <img src="./figs/feature_strip_v2.png" width="100%" alt="支持眼镜与手机；可自托管；带时间戳证据；三层记忆">
  </picture>
</div>

<p align="center">
  更多实拍与界面截图见 <a href="docs/scenarios/glasses_zh.md"><b>Rokid AI 眼镜指南</b></a> 与 <a href="docs/memory_workspace_zh.md"><b>记忆工作台指南</b></a>。
</p>

<h5 align="center">⭐ 如果 LightMem-Omni 对你有帮助，欢迎点一个 Star 让更多人发现它。</h5>

---

<div id="why"></div>

## 🎯 为什么选择 LightMem-Omni

- 🎥 **全天候第一视角采集** — 从 Rokid AI 眼镜或手机持续推流第一视角画面与麦克风音频。
- 🧠 **三层记忆架构** — 滚动更新的*当前记忆*（current）、*短期微事件*（short-term），以及汇总后的*长期情景、习惯与偏好*（long-term）。
- ⏱️ **多模态统一时间轴** — 支持多会话，每个会话内的视频帧、音频分块、ASR 转写与元数据共享同一条对齐的时间轴。
- 🔍 **有据可查的记忆问答** — 每个回答都附带支撑该结论的带时间戳视觉与转写证据。
- 🖥️ **视频与记忆工作台** — 回放已保存视频、上传新视频、浏览记忆图谱，并支持带版本控制和回滚的事件描述编辑。各页面共享中/英文、明/暗主题与字号偏好。详见[记忆工作台](docs/memory_workspace_zh.md)。
- 📂 **可移植的文本记忆** — 支持将 JSON/TXT 导入为可查询的新会话，也支持将单条记忆记录导出为 JSON。
- 👓 **眼镜与网页共享会话** — 在眼镜端开始采集，即可在网页端加入同一实时会话继续提问。
- 🧩 **可插拔多 Harness 研究平台** — 将输入源（眼镜、浏览器、视频）、Agent Harness 与底座模型彻底解耦，研究人员接入新记忆算法或复现其他论文时，无需重写采集、回放与 UI 基础设施。
- 🔌 **面向桌面智能体（CUA）的 MCP Server** — 内置轻量 Model Context Protocol（`stdio` / `streamable-http`）服务（`src/mcp/`），为桌面智能体（`cua-driver`、`trycua/cua`、OpenSky 及通用 MCP 客户端）提供跨任务、工作区隔离、视觉可核验的长期记忆。详见 [CUA MCP Server](#mcp-server)。
- 🔒 **隐私优先、可全本地部署** — 所有采集的音视频、转写与记忆均保留在你自己的设备上（`docker compose up --build` 一键自托管）；将 `OPENAI_BASE_URL`、Embedding 与 WhisperX ASR 全部指向本地模型时，可实现数据不出内网的完全离线运行。生产环境安全加固见[隐私说明](#privacy)。

纯文本记忆系统只知道你输入过的文字，实时助手只看到当前画面，而视频系统只能事后检索。LightMem-Omni 同时覆盖了这三类能力——逐系统对比见[对比其他系统](research/README_zh.md#comparison)。

---

<div id="scenarios"></div>

## 💬 可以问什么

| 场景 | 示例问题 | 使用的记忆层 |
| :--- | :--- | :--- |
| **物品查找** | "我的工牌放哪儿了？" | 当前 + 短期 |
| **对话回顾** | "医生看完报告后跟我说了什么？" | 短期 + 转写 |
| **日程总结** | "我今天下午都做了什么？" | 短期 + 长期 |
| **习惯发现** | "我到办公室之后通常先做什么？" | 长期语义 |
| **实时辅助** | "我现在正看着什么？" | 当前 |

---

<div id="quick-start"></div>

## 🚀 快速开始

先确定你的目标：

- **运行交互式 LightMem-Omni 系统**：按下方 [Docker 部署](#docker)（推荐）或[源码构建](#building-from-source)操作。
- **复现论文离线评测基准**：EM²Mem 基准（EgoLifeQA、Ego-R1 Bench、Video-MME (L)）见 [`research/em2mem/README.md`](research/em2mem/README.md)；LightMem-Ego 端到端评测数据集见 [Google Drive 复现资源](https://drive.google.com/drive/folders/1YZCp8O7Sje-kh3mFpcwnzz19x0tUvELD)。

> [!IMPORTANT]
> **前置条件**
> - **LLM（必需）**：一个兼容 OpenAI 接口的**支持视觉输入的 LLM（VLM）**端点（Base URL、API Key 与模型名）。
> - **文本 Embedding（必需）**：可通过 `EM2MEM_TEXT_EMBED_BACKEND=openai` 直接使用 API（零本地权重，纯 CPU），**或者**下载 `Qwen/Qwen3-Embedding-4B` 到 `docker-data/models/Qwen3-Embedding-4B/`。注意：`EM2MEM_TEXT_EMBED_BACKEND=openai` **与 VLM 复用同一组 `OPENAI_BASE_URL` 和 `OPENAI_API_KEY`**，因此你的端点还需支持 `/v1/embeddings`，且 `EM2MEM_TEXT_EMBED_MODEL` 必须是该服务商提供的模型名（例如 OpenAI 兼容中转站上的 `text-embedding-3-small`，或使用阿里云百炼 `qwen3-vl-plus` 时对应的 `text-embedding-v3` / `text-embedding-v4`）。如果你的 VLM 端点不支持 `/v1/embeddings`，请改为在本地下载 `Qwen/Qwen3-Embedding-4B`。
> - **语音识别 / ASR（可选）**：使用[讯飞开放平台](https://www.xfyun.cn/)**录音文件转写极速版 WebAPI（OST，`ost-api.xfyun.cn`）**，通过 `EM2MEM_XFYUN_APP_ID`、`EM2MEM_XFYUN_API_KEY`、`EM2MEM_XFYUN_API_SECRET` 配置。你可以先禁用 ASR——视频上传、摄像头采集、视觉/描述记忆构建与文字问答仍可正常工作（只是没有语音转写和语音提问转写）。
> - **GPU 与本地权重（可选）**：仅在使用[视觉检索](#visual-retrieval)或[本地 Qwen](#local-qwen) 时需要。

| 路径 | 准备内容 | 额外能力 | GPU |
| :--- | :--- | :--- | :---: |
| 🐳 **[Docker（最小化）](#docker)** | Docker + VLM 与 Embedding API | 完整自托管 Web UI + `M_cur`/`M_st`/`M_lt` | 否 |
| 👁 **[+ 视觉检索](#visual-retrieval)** | `--profile models` + 本地权重 | 帧级视觉匹配 + 本地文本 Embedding | 是（NVIDIA） |
| ⚡ **[+ 本地 Qwen](#local-qwen)** | 源码部署 + GPU 上的 vLLM | 更低首字延迟（`Qwen/Qwen3.5-9B`） | 是（NVIDIA） |
| 👓 **[Rokid 眼镜](docs/scenarios/glasses_zh.md)** | 演示 APK，或改配置重编接入自托管后端 | 免提采集、HUD 显示回答 | 否 |
| 🔌 **[CUA MCP Server](#mcp-server)** | `src/mcp` + 以上任意后端 | 为桌面 CUA 客户端提供跨任务记忆工具 | 否 |

> [!NOTE]
> 视觉检索、本地 Qwen、Rokid 眼镜与 CUA MCP Server 均为**独立可选项**，并非必需。我们日常运行的就是基础 Docker 方案——当仅靠画面描述与转写证据不够用时再加视觉检索，当远程 API 响应偏慢时再接本地 Qwen，需要给桌面智能体接入长期记忆时再启 MCP Server。

<div id="docker"></div>

### 🐳 Docker 部署（推荐）

需要安装 Docker Engine 与 **Docker Compose v2**（使用 `docker compose` 命令，而非旧版 `docker-compose` v1）。

```bash
git clone https://github.com/zjunlp/LightMem-Omni.git
cd LightMem-Omni
cp deploy/.env.example .env
```

> [!WARNING]
> **请在从 `deploy/.env.example` 复制出来的 `.env` 中修改对应项，切勿直接用下方片段覆盖整个文件。** 清空文件会丢失 `EM2MEM_VISUAL_BACKEND=mock`、`EM2MEM_AUTO_*=1` 等必要默认值。

对于**最小化（纯 CPU、零本地权重）**启动，修改 `.env` 中的以下配置：

```bash
# 1. 兼容 OpenAI 的视觉大模型（4 项可使用同一个 VLM）
OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://your-openai-compatible-endpoint/v1
EM2MEM_MEMORY_MODEL=gpt-4o-mini           # 或 gpt-4.1-mini、qwen3-vl-plus 等
EM2MEM_QUERY_RESPOND_MODEL=gpt-4o-mini
EM2MEM_MST_REFINE_MODEL=gpt-4o-mini
EM2MEM_MST_EPISODIC_MODEL=gpt-4o-mini

# 2. 通过 API 获取文本 Embedding（复用上方的 OPENAI_BASE_URL 与 OPENAI_API_KEY；
#    无需下载 Qwen3-Embedding-4B）
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-3-small   # 阿里云百炼：text-embedding-v3 / text-embedding-v4

# 3. 语音识别 ASR（可选，讯飞 OST / 录音文件转写极速版）：
#    填写以下三项凭据以启用语音转写：
# EM2MEM_XFYUN_APP_ID=your-app-id
# EM2MEM_XFYUN_API_KEY=your-api-key
# EM2MEM_XFYUN_API_SECRET=your-api-secret
#    或在没有讯飞账号时禁用 ASR，先测试视频与文本流程：
EM2MEM_SKIP_ASR=1
EM2MEM_STREAM_ASR_ENABLED=0
EM2MEM_AUDIO_ASR_ENABLED=0
```

- 上述四个 `EM2MEM_*_MODEL` 都会接收图像帧，因此必须支持视觉输入（VLM）。
- `EM2MEM_TEXT_EMBED_BACKEND=openai` **复用 `OPENAI_BASE_URL` 与 `OPENAI_API_KEY`**，请确认该端点支持 `/v1/embeddings`，且 `EM2MEM_TEXT_EMBED_MODEL` 与服务商支持的模型名一致。
- `deploy/.env.example` 默认为 `EM2MEM_TEXT_EMBED_BACKEND=local` 并指向 `/data/em2mem/models/Qwen3-Embedding-4B`；改为 `openai` 可跳过本地权重下载。
- **端口冲突？** 如果 `8080` 或 `8000` 已被占用，请在 `.env` 中修改 `FRONTEND_PORT` 和 `BACKEND_PORT`（如直接访问后端，也请同步更新 `EM2MEM_CORS_ORIGINS`）。

启动服务栈：

```bash
docker compose up --build
```

打开 **http://localhost:8080**。Web 容器会自动将 `/api` 代理到后端，因此无需额外配置 CORS。首次构建需要几分钟。

停止服务栈（`docker-data/` 中的运行时数据会保留）：

```bash
docker compose down
```

默认情况下 `EM2MEM_VISUAL_BACKEND=mock`，因此检索基于画面描述（caption）与转写文本运行。当前记忆、短期微事件、长期整合与有据回答均与[演示](#demo)一致——仅关闭了帧级视觉匹配。

> [!TIP]
> **远程服务器与手机浏览器：** 浏览器会在非 `localhost` 的明文 HTTP 地址（如 `http://<server-ip>:8080`）上禁用摄像头与麦克风权限（`getUserMedia`）。如果部署在远程 GPU 服务器上，请通过 SSH 转发端口（`ssh -L 8080:127.0.0.1:8080 <user>@<server>`）后在本地打开 `http://localhost:8080`，或在前面配置 HTTPS/TLS（手机浏览器必须）。

### ✅ 验证部署

*（以下链接以 Docker 默认端口 `8080` 为例；源码部署请将 `8080` 替换为 Vite 默认端口 `5173`。）*

1. **检查后端健康状态：**
   ```bash
   curl http://localhost:8000/ping
   # 或通过 Web 代理访问：
   curl http://localhost:8080/api/ping
   ```
   预期返回 JSON：
   ```json
   {"status":"ok","message":"Em2Mem API is running"}
   ```
   若流程似乎卡住，可用 `docker compose logs -f backend-api backend-workers` 查看容器日志，或查看关键 Worker 日志：`docker-data/logs/`（Docker：`preprocess.log`、`memory.log`、`refine.log`、`query.log`）或 `src/backend/logs/workers/`（源码部署）。
2. **零硬件端到端测试（离线视频）：** 打开 **http://localhost:8080/history-demo/**，上传一段短视频（MP4/MOV/WebM/MKV/AVI，≤ 95 MiB），等待记忆与索引构建完成（短视频通常需要几十秒到两分钟左右，取决于 VLM API 延迟），然后提问——你应该会收到带时间戳视觉/转写证据的回答。*（如想免上传直接试用内置样例，请打开 **`/#/playground`**：其中 `mock-vlm` 可离线零成本运行；Gemini Live 需要配置 `GEMINI_API_KEY`；`StreamHarness` 需要安装可选的外部包 `streamharness`。）*
3. **浏览器实时采集测试（可选）：** 打开 **http://localhost:8080/#/collect**，允许摄像头/麦克风权限（需 `localhost`、SSH 端口转发或 HTTPS），开始采集并对当前视频流提问。
4. **查看记忆图谱：** 打开 **http://localhost:8080/memories/** 浏览情景/语义图谱及记录。

### ⚙️ 可选扩展与源码部署

<div id="visual-retrieval"></div>

<details>
<summary><b>👁 添加视觉检索与本地 Embedding（可选，GPU）</b></summary>
<p>需要配备 <b>NVIDIA GPU</b> 并安装 <b>NVIDIA Container Toolkit</b>。同时运行 <code>VLM2Vec-V2.0</code> 与 <code>Qwen3-Embedding-4B</code> 两个模型容器建议至少 <b>≥ 24 GB 显存</b>。</p>
<blockquote><p><b>说明 — 宿主机 CUDA / 驱动要求：</b><code>docker/model.Dockerfile</code> 基于 <code>nvidia/cuda:13.0.2-cudnn-runtime-ubuntu24.04</code> 构建，因此宿主机需要兼容 <b>CUDA 13.0</b> 的 NVIDIA 驱动（可运行 <code>nvidia-smi</code> 查看当前驱动支持的最高 CUDA 版本——Linux 驱动通常需 <b>R580+ / ≥ 580</b>）。</p></blockquote>
<p>将权重下载到 <code>docker-data/models/</code>：</p>
<pre><code>pip install -U huggingface_hub
huggingface-cli download Qwen/Qwen3-Embedding-4B --local-dir docker-data/models/Qwen3-Embedding-4B
huggingface-cli download VLM2Vec/VLM2Vec-V2.0 --local-dir docker-data/models/VLM2Vec-V2.0</code></pre>
<p><i>（如果访问 Hugging Face 较慢，可在命令前加 <code>HF_ENDPOINT=https://hf-mirror.com</code>。）</i></p>
<p>在 <code>.env</code> 中将后端指向 Compose 模型服务（保持 <code>EM2MEM_VLM2VEC_EMBED_URL=http://vlm2vec:18091</code> 与 <code>EM2MEM_TEXT_EMBED_URL=http://text-embedding:18096</code> 不变）：</p>
<pre><code>EM2MEM_VISUAL_BACKEND=remote
EM2MEM_TEXT_EMBED_BACKEND=remote</code></pre>
<p>启动包含 GPU 模型服务的完整栈：</p>
<pre><code>docker compose --profile models up --build</code></pre>
<p>此命令会在 GPU 上运行 <code>vlm2vec</code> 和 <code>text-embedding</code>，同时保持 <code>backend-workers</code> 仅使用 CPU（GPU 宿主机的推荐默认方式）。如果还需要在 <code>backend-workers</code> 内部直接访问 GPU，请叠加 GPU 配置：</p>
<pre><code>docker compose -f compose.yaml -f compose.gpu.yaml --profile models up --build</code></pre>
<p>模型目录需与 <code>.env</code> 中的路径一致——详见 <a href="deploy/DOCKER_zh.md"><code>deploy/DOCKER_zh.md</code></a>。</p>
<h4>源码部署开启方式（不使用 Docker）</h4>
<p>如果你采用源码部署（例如需要与<a href="#local-qwen">本地 Qwen3.5-9B</a> 同时启用），按需在 <code>src/backend/.venv</code> 中安装 GPU 版 PyTorch（<code>pip install -e ".[gpu]"</code>），并将权重下载到 <code>src/backend/models/</code>：</p>
<pre><code>huggingface-cli download Qwen/Qwen3-Embedding-4B --local-dir src/backend/models/Qwen3-Embedding-4B
huggingface-cli download VLM2Vec/VLM2Vec-V2.0 --local-dir src/backend/models/VLM2Vec-V2.0</code></pre>
<p>在 <code>src/backend/.env</code> 中修改以下配置（保持默认的 <code>127.0.0.1</code> 服务地址，多卡主机按需调整 <code>EM2MEM_VLM2VEC_DEVICE</code> 与 <code>EM2MEM_TEXT_EMBED_CUDA_VISIBLE_DEVICES</code> 指向空闲 GPU）：</p>
<pre><code>EM2MEM_VISUAL_BACKEND=remote
EM2MEM_VLM2VEC_MODEL_PATH=models/VLM2Vec-V2.0
EM2MEM_TEXT_EMBED_BACKEND=remote
EM2MEM_TEXT_EMBED_MODEL=models/Qwen3-Embedding-4B</code></pre>
<p>随后运行 <code>cd src/backend &amp;&amp; bash scripts/start_online_all_workers.sh</code>，脚本会自动随 Worker 一并拉起本地 <code>vlm2vec_embedding</code> 和 <code>qwen3_embedding</code> 服务。</p>
</details>

<div id="local-qwen"></div>

<details>
<summary><b>⚡ 本地部署 Qwen3.5-9B 降低延迟（可选，GPU，源码部署）</b></summary>
<p>以下辅助脚本适用于 <b>Linux GPU 源码部署</b>（不适用于 Docker 后端容器内部）。</p>
<blockquote><ul><li><b>仍需远程 API：</b><code>local-qwen35</code> 配置<b>仅将回答生成（query-response）LLM 放在本地</b>以降低首字延迟。记忆构建、短期精炼与检索仍会调用你的远程 OpenAI 兼容端点，因此仍然需要配置 <code>OPENAI_API_KEY</code> 与 <code>OPENAI_BASE_URL</code>。同时请核对 <code>src/backend/.env</code> 中的 <code>EM2MEM_EXTERNAL_OPENAI_MODEL</code>——保持留空（默认）以复用你在上方配置的远程 VLM 模型，或显式填为你的远程 VLM 模型名。</li><li><b>显存与视觉检索联用：</b>通过 vLLM 部署 <code>Qwen/Qwen3.5-9B</code>（<code>--max-model-len 16384</code>、<code>--gpu-memory-utilization 0.94</code>）需要一张<b>独立、显存 ≥ 24 GB 的 NVIDIA GPU</b>（如 RTX 3090 / 4090 / A100）。它可与<a href="#visual-retrieval">源码部署版视觉检索与本地 Embedding</a> 共用 <code>start_online_all_workers.sh</code> 同时运行；请错开 GPU 卡号（<code>EM2MEM_LOCAL_LLM_CUDA_VISIBLE_DEVICES</code> 与 Embedding/Worker 卡号分开），若共用同一张卡请调低 <code>EM2MEM_LOCAL_LLM_GPU_MEMORY_UTILIZATION</code> 以避免 OOM。</li></ul></blockquote>
<p>这些脚本会创建独立的 <code>.venv_vllm</code> 环境，从 ModelScope 下载 <code>Qwen/Qwen3.5-9B</code> 到 <code>src/backend/models/Qwen3.5-9B</code>，并默认使用 2 号 GPU（<code>EM2MEM_LOCAL_LLM_CUDA_VISIBLE_DEVICES=2</code>——可在 <code>src/backend/.env</code> 中改为空闲卡号，例如单卡机器改为 <code>0</code>）。下载完成后，请将 <code>src/backend/.env</code> 中的 <code>EM2MEM_LOCAL_LLM_MODEL_PATH</code> 从 <code>/path/to/Qwen3.5-9B</code> 改为 <code>models/Qwen3.5-9B</code>（或实际下载路径），并确认 <code>EM2MEM_EXTERNAL_OPENAI_MODEL</code> 留空或改为你的远程 VLM 模型名。</p>
<pre><code>cd src/backend
bash scripts/setup_local_qwen35_env.sh
bash scripts/download_local_qwen35_model.sh
# 在 src/backend/.env 中将 EM2MEM_LOCAL_LLM_MODEL_PATH 改为 models/Qwen3.5-9B
bash scripts/select_llm_profile.sh local-qwen35
# 如果 Worker 已在运行则重启；否则先执行 bash scripts/start_api.sh：
bash scripts/stop_server_and_workers.sh --keep-api --force
bash scripts/start_online_all_workers.sh
# 冒烟测试：
bash scripts/local_qwen35_health.sh
.venv/bin/python scripts/smoke_test_local_qwen35.py</code></pre>
<p>详情与配置说明：<a href="src/backend/README.md"><code>src/backend/README.md</code></a> 与 <a href="src/backend/DEPLOYMENT.md"><code>src/backend/DEPLOYMENT.md</code></a>。</p>
</details>

<div id="building-from-source"></div>

<details>
<summary><b>🛠️ 源码构建（不使用 Docker）</b></summary>
<p>源码辅助脚本（<code>scripts/*.sh</code>）适用于 Linux 环境；在 macOS 或 Windows 上请使用 <a href="#docker">Docker</a>（Windows 亦可使用 WSL2）。请先启动<b>后端</b>，再启动 <b>Web 前端</b>。</p>
<h4>1. 后端（Linux x86_64、Python 3.10–3.12、ffmpeg/ffprobe；推荐 Python 3.11）</h4>
<pre><code>cd src/backend
python -m venv .venv &amp;&amp; source .venv/bin/activate
python -m pip install --upgrade pip &amp;&amp; python -m pip install -e .
cp .env.example .env</code></pre>
<p><b>Python 版本说明：</b><code>src/backend/pyproject.toml</code> 中锁定的依赖（如 <code>numpy==2.0.2</code>）需要 <b>Python 3.10–3.12</b>，暂不支持 Python &ge; 3.13。若系统默认 <code>python</code> 为 3.13+，请使用 <code>python3.11 -m venv .venv</code>（或 conda 创建 Python 3.11 环境）。</p>
<p><b>重要提示：</b>与 <code>deploy/.env.example</code> 不同，<code>src/backend/.env.example</code> 默认使用本地 GPU <code>whisperx</code> ASR、<code>EM2MEM_VISUAL_BACKEND=remote</code>、占位符路径 <code>/path/to/...</code>，且 <code>start_online_all_workers.sh</code> 默认将 Worker 绑定到 GPU 0–3。<b>请在 <code>src/backend/.env</code> 中修改对应项，切勿直接用下方片段覆盖整个文件。</b></p>
<p>仅通过 <code>pip install -e .</code> 进行最小化 CPU / 纯 API 运行时，请更新 <code>src/backend/.env</code> 中的以下键：</p>
<pre><code>OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://your-openai-compatible-endpoint/v1
EM2MEM_MEMORY_MODEL=gpt-4o-mini
EM2MEM_QUERY_RESPOND_MODEL=gpt-4o-mini
EM2MEM_MST_REFINE_MODEL=gpt-4o-mini
EM2MEM_MST_EPISODIC_MODEL=gpt-4o-mini
EM2MEM_VISUAL_BACKEND=mock
# 文本 Embedding 复用上方的 OPENAI_BASE_URL 与 OPENAI_API_KEY
EM2MEM_TEXT_EMBED_BACKEND=openai
EM2MEM_TEXT_EMBED_MODEL=text-embedding-3-small   # 阿里云百炼：text-embedding-v3 / text-embedding-v4
# ASR（可选，讯飞 OST / 录音文件转写极速版）：填写凭据并将 backend 设为 xfyun，
# EM2MEM_XFYUN_APP_ID=your-app-id
# EM2MEM_XFYUN_API_KEY=your-api-key
# EM2MEM_XFYUN_API_SECRET=your-api-secret
# 或禁用 ASR 并跳过 WhisperX 预加载，先测试视频/文本流程：
EM2MEM_SKIP_ASR=1
EM2MEM_STREAM_ASR_ENABLED=0
EM2MEM_AUDIO_ASR_ENABLED=0
EM2MEM_STREAM_ASR_BACKEND=xfyun
EM2MEM_AUDIO_ASR_BACKEND=xfyun
EM2MEM_WHISPERX_PRELOAD=0</code></pre>
<p><b>GPU 与端口配置：</b>在单卡主机或共享多卡服务器上（例如 0 号卡被他人占用时），请在 <code>src/backend/.env</code> 中修改 Worker 的 GPU 卡号：<code>EM2MEM_ASR_CUDA_VISIBLE_DEVICES</code>、<code>EM2MEM_STREAM_ASR_CUDA_VISIBLE_DEVICES</code>、<code>EM2MEM_TEXT_EMBED_CUDA_VISIBLE_DEVICES</code> 与 <code>EM2MEM_QUERY_CUDA_VISIBLE_DEVICES</code>（单卡机器全部设为 <code>0</code>，共享服务器设为各自空闲的卡号）。若 <code>8000</code> 端口被占用，请在 <code>src/backend/.env</code> 中设置 <code>EM2MEM_API_PORT</code>，并在启动前端时传入 <code>LIGHTMEM_BACKEND_URL=http://127.0.0.1:&lt;port&gt;</code>。</p>
<p>启动 API 与 Worker（两个脚本都会启动后台守护进程，日志写入 <code>src/backend/logs/</code>）：</p>
<pre><code>bash scripts/start_api.sh
bash scripts/start_online_all_workers.sh
python -m scripts.monitor_online_pipeline --watch   # 正常状态：status=ready, pid=True, last_error=-
bash scripts/stop_server_and_workers.sh             # 停止全部进程</code></pre>
<p>详情见 <a href="src/backend/README.md"><code>src/backend/README.md</code></a> 与 <a href="src/backend/DEPLOYMENT.md"><code>src/backend/DEPLOYMENT.md</code></a>。</p>
<h4>2. Web 前端（Node.js 20+ 与 npm）</h4>
<pre><code>cd src/clients/web
npm ci
npm run dev</code></pre>
<p>打开 Vite 打印的地址（默认 <code>http://localhost:5173</code>）。Vite 默认已将 <code>/api</code> 代理到 <code>http://127.0.0.1:8000</code>（如需指向其他后端端口，请运行 <code>LIGHTMEM_BACKEND_URL=http://127.0.0.1:8001 npm run dev</code>）。</p>
<p>若不使用开发代理而直接请求后端，请创建 <code>src/clients/web/.env.local</code>，并确保 <code>src/backend/.env</code> 中的 <code>EM2MEM_CORS_ORIGINS</code> 允许 <code>http://localhost:5173</code>：</p>
<pre><code>VITE_API_BASE_URL=http://127.0.0.1:8000</code></pre>
<p>详情见 <a href="src/clients/web/README.md"><code>src/clients/web/README.md</code></a></p>
</details>

### 📚 更多指南

- [Rokid AI 眼镜场景指南](docs/scenarios/glasses_zh.md) — APK 安装、自托管重编、按键操作与网页协同模式。
- [记忆工作台指南](docs/memory_workspace_zh.md) — Web 页面说明、交互式图谱、编辑回滚与导入导出。
- [科研与研究概览](research/README_zh.md) — EM²Mem 架构图、可插拔平台设计、实验结果与对比分析。
- [平台架构与 Harness 指南](src/backend/docs/platform_v2_zh.md) — 共享会话 API、EM²Mem Online、StreamHarness、模型直连流式（Gemini Live）与部署说明。
- [记忆性能指南](src/backend/docs/memory_performance.md) — 离线基准测试、缓存限制与扩展点。

---

<div id="mcp-server"></div>

## 🔌 面向桌面智能体的 CUA MCP Server

将任意兼容 MCP 的桌面操作智能体（`QwenLM/open-computer-use` / `cua-driver`、`trycua/cua`、OpenSky 或通用 MCP 客户端）接入 LightMem-Omni 持久、工作区隔离的多模态记忆（`M_cur → M_st → M_lt`）。除记录跨任务 CUA 操作轨迹外，`lightmem_mcp` 还能将第一视角与屏幕经历（含眼镜/网页会话）桥接给桌面智能体——通过语义图谱召回用户习惯（`get_semantic_routines`），并借助带签名、会话隔离的 `evidence_refs` 按需返回可核验的原始截图（`get_evidence_frames`）。高频桌面截图经由 `DesktopCaptureBridge` 走 HTTP multipart（`POST /v2/sessions/{sid}/frames`）旁路上传，使 MCP 通道（`stdio` 或 `streamable-http`）保持轻量。

| 分类 | 暴露的 MCP 工具（8 个） |
| :--- | :--- |
| **生命周期与写入巩固** | `start_memory_session`、`record_observation`、`finish_memory_session`、`get_memory_build_status` |
| **跨任务召回与视觉核验** | `search_screen_memory`、`get_recent_events`、`get_semantic_routines`、`get_evidence_frames` |

<details>
<summary><b>安装与 MCP 客户端配置</b></summary>
<pre><code>cd src/mcp
pip install -e .
# 本地 stdio 传输（推荐桌面 CUA 客户端使用）：
LIGHTMEM_BASE_URL=http://127.0.0.1:8000 LIGHTMEM_WORKSPACE_ID=my_desktop \
  python -m lightmem_mcp --transport stdio
# 或远程 streamable-http 传输：
LIGHTMEM_BASE_URL=http://127.0.0.1:8000 \
  python -m lightmem_mcp --transport streamable-http --host 0.0.0.0 --port 8765</code></pre>
<p>在 MCP 客户端配置中加入 <code>lightmem-omni</code>（与 <code>cua-driver</code> 联调的完整双 MCP 配置见 <a href="src/mcp/examples/mcp_client_configs/qwen_open_computer_use.json"><code>qwen_open_computer_use.json</code></a>）：</p>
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

客户端配置、双 MCP 联调演示、OpenSky sidecar 及确定性跨任务轨迹回放基准见：[`src/mcp/README.md`](src/mcp/README.md)。

---

<div id="repository-layout"></div>

## 📦 仓库结构

| 路径 | 内容说明 | 文档 |
| :--- | :--- | :--- |
| [`docs/`](docs/) | 功能与场景使用指南（记忆工作台、Rokid AI 眼镜） | [记忆工作台](docs/memory_workspace_zh.md) · [眼镜](docs/scenarios/glasses_zh.md) |
| [`research/`](research/) | 科研概览、架构创新与实验结果、EM²Mem 离线基准及 StreamHarness 复现 | [概览](research/README_zh.md) · [EM²Mem](research/em2mem/README.md) · [StreamHarness](research/streamharness/README.md) |
| [`configs/`](configs/) | 声明式模型、Harness、设备与 Profile 注册配置（`models/`、`harnesses/`、`devices/`、`profiles/`、`app.yaml`） | [`default_models.yaml`](configs/models/default_models.yaml) |
| [`src/protocols/`](src/protocols/) | 跨端统一的观测、会话与事件协议定义 | [README](src/protocols/README.md) |
| [`src/backend/`](src/backend/) | 模块化 FastAPI 平台服务（`api/`、`ingress/`、`services/`、`registries/`、`contracts/`、`harnesses/`、`storage/`）及 EM²Mem Online Workers | [README](src/backend/README.md) · [平台指南](src/backend/docs/platform_v2_zh.md) |
| [`src/clients/web/`](src/clients/web/) | Web 平台前端（首页、Playground、Memory Studio、Scenarios、Devices、回放/上传、图谱、编辑与导入导出） | [README](src/clients/web/README.md) |
| [`src/clients/glasses/rokid/`](src/clients/glasses/rokid/) | Rokid AI 眼镜 Android 应用（Kotlin、Jetpack Compose、CameraX） | [README](src/clients/glasses/rokid/README.md) |
| [`src/mcp/`](src/mcp/) | CUA MCP Server（`lightmem_mcp`）、`DesktopCaptureBridge`、客户端配置与跨任务演示 | [README](src/mcp/README.md) |
| [`compose.yaml`](compose.yaml)、[`deploy/`](deploy/) | Docker Compose 栈与部署说明 | [DOCKER_zh.md](deploy/DOCKER_zh.md) |

---

<div id="roadmap"></div>

## 🗺️ 路线图

- [x] 记忆工作台 — 按会话浏览所有记忆层级、查看情景与语义图谱、支持回滚的记录编辑、重命名会话，以及记忆导入导出。
- [x] 全站明/暗主题、中/英文切换与三档字号。
- [x] 视频上传与回放，无需眼镜即可测试整条流水线。
- [x] 可插拔的 ASR、VLM 与 Embedding 后端。
- [x] 发布端到端评测数据集与复现脚本（[Google Drive 资源](https://drive.google.com/drive/folders/1YZCp8O7Sje-kh3mFpcwnzz19x0tUvELD)）。
- [x] CUA MCP Server（`src/mcp/`）— 通过 `stdio` / `streamable-http` 暴露 8 个记忆工具，为桌面智能体提供工作区隔离、语义习惯召回与带签名视觉证据帧。
- [ ] 原生手机 App — 目前手机端为手机浏览器中的 Web 前端。

---

<div id="citation"></div>

## 📄 引用

如果 LightMem-Omni 对你有帮助，请引用我们的论文：

```bibtex
@article{chen2026lightmemego,
  title={LightMem-Ego: Your AI Memory for Everyday Life},
  author={Chen, Yijun and Xiao, Boyi and Zhao, Yixian and Xia, Haoting and Xu, Buqiang and Fang, Jizhan and Li, Yanya and Zheng, Yaqi and Wang, Xuehai and Xue, Zirui and others},
  journal={arXiv preprint arXiv:2607.11487},
  year={2026}
}
```

后端的长期记忆层（`M_lt`）由 **EM²Mem** 构建，该论文已被 **EMNLP 2026 Findings** 录用。使用该模块时请一并引用：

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

## 🔗 相关项目

本仓库隶属于 ZJUNLP **LightMem** 系列，专注于解决长周期 LLM 智能体中的上下文膨胀、Token 消耗过高与缓存利用率低下问题：

- [LightMem](https://github.com/zjunlp/LightMem) — 面向 LLM 与 AI 智能体的轻量高效记忆管理框架
- [LightRSI](https://github.com/zjunlp/LightRSI) — 面向长程 LLM 智能体递归自我改进的模块化框架
- [EM²Mem](https://arxiv.org/abs/2609.00551) **（EMNLP 2026 Findings）** — 面向长视频问答的以事件为中心的多模态记忆，也是本系统的长期记忆引擎（[代码概览](https://github.com/zjunlp/LightMem/blob/main/EM2Mem.md)）

---

<div id="acknowledgements"></div>

## 🙏 致谢

LightMem-Omni 受益于记忆增强智能体、第一视角多模态理解与可穿戴 AI 助手领域的诸多研究工作。感谢所有参与系统研发与协作的贡献者。

---

<div id="license"></div>

## ⚖️ 许可证

本项目基于 [MIT License](LICENSE) 开源。

---

<div id="privacy"></div>

## 🔐 隐私说明

LightMem-Omni 会处理摄像头画面、麦克风音频、转写文本以及生成的记忆数据。本项目面向研究与演示发布；如需用于生产环境，请自行补充 HTTPS、访问控制、静态加密、数据留存/删除策略与明确的用户知情同意。运行时媒体与记忆数据仅写入本地被 Git 忽略的目录。

---

<div id="star-history"></div>

## ⭐ Star History

<p align="center">
  <a href="https://github.com/zjunlp/LightMem-Omni"><img src="https://img.shields.io/github/stars/zjunlp/LightMem-Omni?style=social" alt="GitHub Stars"></a>
</p>

<div align="center">
  <a href="https://star-history.com/#zjunlp/LightMem-Omni&Date"><img src="https://api.star-history.com/svg?repos=zjunlp/LightMem-Omni&type=Date" width="70%" alt="Star history chart"></a>
</div>
