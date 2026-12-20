<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/hero_lockup_dark.png">
    <img src="./figs/hero_lockup.png" width="100%" alt="LightMem-Ego：面向日常生活的 AI 记忆系统">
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
  <a href="https://github.com/zjunlp/LightMem-Ego/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="#quick-start"><b>🚀 快速开始</b></a> &nbsp;·&nbsp;
  <a href="https://www.bilibili.com/video/BV1oANw62EA3/"><b>🎬 观看演示视频</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/zjunlp/LightMem-Ego/releases/download/v1.0.0/app-release.apk"><b>📱 眼镜 APK</b></a> &nbsp;·&nbsp;
  <a href="#mcp-server"><b>🔌 CUA MCP Server</b></a>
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
  <b>LightMem-Ego</b> 是端到端系统；其长期记忆层（<code>M_lt</code>）由 <a href="https://arxiv.org/abs/2609.00551"><b>EM²Mem</b></a>（EMNLP 2026 Findings）驱动，隶属于 ZJUNLP <a href="https://github.com/zjunlp/LightMem">LightMem</a> 项目系列。
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/research_strip_dark.png">
    <img src="./figs/research_strip.png" width="88%" alt="EM²Mem 对比最强基线：Video-MME (L) 76.8、Ego-R1 Bench 67.7、EgoLifeQA 66.0，单次查询快 4.67 倍">
  </picture>
</div>

<details open>
<summary><b>📑 目录</b></summary>
<ul>
  <li><a href="#news">📢 最新动态</a></li>
  <li><a href="#demo">🎬 效果演示</a></li>
  <li><a href="#why">🎯 为什么选择 LightMem-Ego</a></li>
  <li><a href="#scenarios">💬 可以问什么</a></li>
  <li><a href="#quick-start">🚀 快速开始</a></li>
  <li><a href="#mcp-server">🔌 CUA MCP Server</a></li>
  <li><a href="#workspace">🧠 记忆工作台</a></li>
  <li><a href="#architecture">🏗️ 工作原理</a></li>
  <li><a href="#results">📊 实验结果</a></li>
  <li><a href="#comparison">🆚 对比其他系统</a></li>
  <li><a href="#repository-layout">📦 仓库结构</a></li>
  <li><a href="#roadmap">🗺️ 路线图</a></li>
  <li><a href="#citation">📄 引用</a></li>
  <li><a href="#related-works">🔗 相关项目</a></li>
  <li><a href="#license">⚖️ 许可证</a></li>
  <li><a href="#privacy">🔐 隐私说明</a></li>
</ul>
</details>

---

<div id="news"></div>

## 📢 最新动态

- **[2026-12]** 🔌 **CUA MCP Server** — 为桌面操作智能体新增跨任务、视觉可核验的长期记忆能力。详见 [MCP 文档](src/mcp/README.md)。
- **[2026-12]** 🧩 **模块化平台重构** — 将系统重构为可插拔多 Harness 研究平台，并推出全新 Web **Playground**，支持独立切换 Agent Harness、输入源与模型。详见[平台指南](src/backend/docs/platform_v2_zh.md)。
- **[2026-11]** 🎉🎉🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) 被 **AAAI 2027 Demo** 录用！
- **[2026-11]** 🖥️ Web 工作台新增**已保存视频回放与上传**、独立**记忆浏览器**、管理员门控**编辑**以及 JSON/TXT **记忆导入**与 JSON **导出**。在线**记忆更新**优化了检索、带时间戳的**证据选择**与版本化发布。详见[前端指南](src/clients/web/README.md)与[后端更新说明](src/backend/docs/online_memory_upgrade.md)。
- **[2026-09]** ✨ 后端与 Web UI 新增**多会话**支持、在线记忆**编辑**与流式回答。
- **[2026-08]** 🎉🎉🎉 后端长期记忆引擎 [**EM²Mem: Event-Centric Multimodal Memory for Large Language Models**](https://arxiv.org/abs/2609.00551) 被 **EMNLP 2026 Findings** 录用！
- **[2026-07-13]** 📄 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://arxiv.org/abs/2607.11487) 发布于 arXiv。
- **[2026-07]** 📦 **v1.0.0 发布** — [下载 Rokid AI 眼镜 APK](https://github.com/zjunlp/LightMem-Ego/releases/tag/v1.0.0)，并使用 [Docker](https://github.com/zjunlp/LightMem-Ego/blob/main/deploy/DOCKER_zh.md) 复现完整服务栈。
- **[2026-05]** 🎉 [**LightMem-Ego: Your AI Memory for Everyday Life**](https://github.com/zjunlp/LightMem-Ego) 正式开源。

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

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="./src/clients/glasses/rokid/assets/glass_1_01.png" width="250" alt="在 Rokid AI 眼镜上提问">
      <br><b>Rokid AI 眼镜免提使用</b><br>支持语音提问或预设问题
    </td>
    <td align="center" width="50%">
      <img src="./src/clients/glasses/rokid/assets/demo_slide7_cropped_for_emnlp_01.png" width="250" alt="基于真实场景记忆的回答">
      <br><b>基于记忆的有据回答</b><br>时间戳 + 视觉证据
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="./src/clients/glasses/rokid/assets/frontend_rokid.png" width="620" alt="在网页端针对同一实时会话输入文字提问">
      <br><b>网页端共享同一会话</b><br>不便说话时可直接打字提问
    </td>
  </tr>
</table>

<div align="center">
  <img src="./figs/web_platform_home.png" width="85%" alt="LightMem-Ego Web 平台首页界面，包含 Playground、Memory Studio、Scenarios 与 Devices 四个模块">
  <br><b>新版 Web 平台界面</b> — 集成 Playground、Memory Studio、Scenarios 与 Devices 四个模块
</div>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/feature_strip_v2_dark.png">
    <img src="./figs/feature_strip_v2.png" width="100%" alt="支持眼镜与手机；可自托管；带时间戳证据；三层记忆">
  </picture>
</div>

<h5 align="center">⭐ 如果 LightMem-Ego 对你有帮助，欢迎点一个 Star 让更多人发现它。</h5>

---

<div id="why"></div>

## 🎯 为什么选择 LightMem-Ego

- 🎥 **全天候第一视角采集** — 从 Rokid AI 眼镜或手机持续推流第一视角画面与麦克风音频。
- 🧠 **三层记忆架构** — 滚动更新的*当前记忆*（current）、*短期微事件*（short-term），以及汇总后的*长期情景、习惯与偏好*（long-term）。
- ⏱️ **多模态统一时间轴** — 支持多会话，每个会话内的视频帧、音频分块、ASR 转写与元数据共享同一条对齐的时间轴。
- 🔍 **有据可查的记忆问答** — 每个回答都附带支撑该结论的带时间戳视觉与转写证据。
- 🖥️ **视频与记忆工作台** — 回放已保存视频、上传新视频、浏览记忆图谱，并支持带版本控制和回滚的事件描述编辑。各页面共享中/英文、明/暗主题与字号偏好。
- 📂 **可移植的文本记忆** — 支持将 JSON/TXT 导入为可查询的新会话，也支持将单条记忆记录导出为 JSON。
- 👓 **眼镜与网页共享会话** — 在眼镜端开始采集，即可在网页端加入同一实时会话继续提问。
- 🧩 **可插拔多 Harness 研究平台** — 将输入源（眼镜、浏览器、视频）、Agent Harness 与底座模型彻底解耦，研究人员接入新记忆算法或复现其他论文时，无需重写采集、回放与 UI 基础设施。
- 🔌 **面向桌面智能体（CUA）的 MCP Server** — 内置轻量 Model Context Protocol（`stdio` / `streamable-http`）服务（`src/mcp/`），为桌面智能体（`cua-driver`、`trycua/cua`、OpenSky 及通用 MCP 客户端）提供跨任务、工作区隔离、视觉可核验的长期记忆。
- 🔒 **隐私优先、可全本地部署** — 所有采集的音视频、转写与记忆均保留在你自己的设备上（`docker compose up --build` 一键自托管）；将 `OPENAI_BASE_URL`、Embedding 与 WhisperX ASR 全部指向本地模型时，可实现数据不出内网的完全离线运行。生产环境安全加固见[隐私说明](#privacy)。

纯文本记忆系统只知道你输入过的文字，实时助手只看到当前画面，而视频系统只能事后检索。LightMem-Ego 同时覆盖了这三类能力——逐系统对比见[对比其他系统](#comparison)。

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

- **运行交互式 LightMem-Ego 系统**：按下方 [Docker 部署](#docker)（推荐）或[源码构建](#building-from-source)操作。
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
| 👓 **[Rokid 眼镜](#rokid-glasses)** | 演示 APK，或改配置重编接入自托管后端 | 免提采集、HUD 显示回答 | 否 |
| 🔌 **[CUA MCP Server](#mcp-server)** | `src/mcp` + 以上任意后端 | 为桌面 CUA 客户端提供跨任务记忆工具 | 否 |

> [!NOTE]
> 视觉检索、本地 Qwen、Rokid 眼镜与 CUA MCP Server 均为**独立可选项**，并非必需。我们日常运行的就是基础 Docker 方案——当仅靠画面描述与转写证据不够用时再加视觉检索，当远程 API 响应偏慢时再接本地 Qwen，需要给桌面智能体接入长期记忆时再启 MCP Server。

<div id="docker"></div>

### 🐳 Docker 部署（推荐）

需要安装 Docker Engine 与 **Docker Compose v2**（使用 `docker compose` 命令，而非旧版 `docker-compose` v1）。

```bash
git clone https://github.com/zjunlp/LightMem-Ego.git
cd LightMem-Ego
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

<div id="mcp-server"></div>

### 🔌 面向桌面智能体的 CUA MCP Server（可选）

将任意兼容 MCP 的桌面操作智能体（`QwenLM/open-computer-use` / `cua-driver`、`trycua/cua`、OpenSky 或通用 MCP 客户端）接入 LightMem-Ego 持久、工作区隔离的多模态记忆（`M_cur → M_st → M_lt`）。除记录跨任务 CUA 操作轨迹外，`lightmem_mcp` 还能将第一视角与屏幕经历（含眼镜/网页会话）桥接给桌面智能体——通过语义图谱召回用户习惯（`get_semantic_routines`），并借助带签名、会话隔离的 `evidence_refs` 按需返回可核验的原始截图（`get_evidence_frames`）。高频桌面截图经由 `DesktopCaptureBridge` 走 HTTP multipart（`POST /v2/sessions/{sid}/frames`）旁路上传，使 MCP 通道（`stdio` 或 `streamable-http`）保持轻量。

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
<p>在 MCP 客户端配置中加入 <code>lightmem-ego</code>（与 <code>cua-driver</code> 联调的完整双 MCP 配置见 <a href="src/mcp/examples/mcp_client_configs/qwen_open_computer_use.json"><code>qwen_open_computer_use.json</code></a>）：</p>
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

客户端配置、双 MCP 联调演示、OpenSky sidecar 及确定性跨任务轨迹回放基准见：[`src/mcp/README.md`](src/mcp/README.md)。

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

<div id="rokid-glasses"></div>

<details>
<summary><b>👓 Rokid AI 眼镜（可选）</b></summary>
<ul><li><b>体验官方演示服务器（预编译 APK）：</b>发布的 <code>app-release.apk</code> 在编译时已写死指向我们的演示服务器（<code>https://lightmem-ego.zjukg.cn/api</code>），运行时无法切换到自托管后端：<pre><code>adb install -r app-release.apk</code></pre></li><li><b>连接你自己部署的后端（从源码编译，需 JDK + Android SDK）：</b>必须先将 <a href="src/clients/glasses/rokid/app/src/main/java/cn/zjukg/lightmem/glass/lightmem_ego/LightMemEgoConfig.kt"><code>LightMemEgoConfig.kt</code></a> 中的 <code>API_BASE_URL</code> 改为你自己的后端地址，再重新编译并安装：<pre><code>cd src/clients/glasses/rokid
./gradlew assembleDebug        # Windows: .\gradlew.bat assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk</code></pre></li></ul>
<p>详见 <a href="src/clients/glasses/rokid/README.md"><code>src/clients/glasses/rokid/README.md</code></a>。</p>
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

### 📚 更多平台与研究指南

- [平台架构与 Harness 指南](src/backend/docs/platform_v2_zh.md) — 共享会话 API、EM²Mem Online、StreamHarness、模型直连流式（Gemini Live）与部署说明。
- [记忆性能指南](src/backend/docs/memory_performance.md) — 离线基准测试、缓存限制与扩展点。

---

<div id="workspace"></div>

## 🧠 记忆工作台

回答质量取决于背后的记忆质量，因此 Web UI 内置了一个记忆工作台：打开同一批会话，即可查看存了什么、修正错误内容，以及导入导出记忆。

一次 Web 构建同时提供首页上的四个模块，以及记忆浏览和视频回放两个直达入口。详见 [Harness 与部署指南](src/backend/docs/platform_v2_zh.md)。

> [!TIP]
> **第一次打开应该点哪个页面？**
> - **浏览器摄像头/麦克风实时采集与问答：** 打开 **`/#/collect`**。
> - **上传或回放已保存视频：** 打开 **`/history-demo/`**。
> - **独立记忆归档（图谱、编辑、JSON/TXT 导入导出）：** 打开 **`/memories/`**。*（相比之下，**`/#/memory`** 会将当前活跃的 Playground 会话与历史归档目录并列展示。）*
> - **试用内置样例或对比不同后端：** 打开 **`/#/playground`**。这里的 **Harness** 指可插拔的运行时/记忆策略（例如 `em2mem_online` 对应 LightMem-Ego 三层记忆流水线，或 Gemini Live 等模型直连流式模式）；`/#/scenarios` 中的 **cockpit（座舱）** 是可选的多视角模拟驾驶预设。注意：`mock-vlm` 可离线零成本运行，**Gemini Live** 需要 `GEMINI_API_KEY`，**StreamHarness** 需要安装可选的外部包 `streamharness`。

| 页面 | 用途 |
| :--- | :--- |
| `/#/playground` | 针对样例、摄像头画面或观测输入提问。可独立选择 Harness 与输入源，点击 Settings 打开模型与采样设置。 |
| `/#/memory` | 查看活跃的 Playground 会话及历史归档记忆目录。 |
| `/#/scenarios` | 浏览四个录制示例，或在座舱（cockpit）中模拟一次行程。 |
| `/#/devices` | 查看 Rokid 客户端下载与浏览器采集指引。 |
| `/#/collect` | 使用 EM²Mem 进行实时采集、监控处理进度并提问。 |
| `/history-demo/` | 选择已保存视频或上传新视频，回放视频、查看回答证据并跳转到该会话的记忆。 |
| `/memories/` | 浏览会话记忆与图谱、编辑 30 秒事件描述、回滚修改，以及导入或导出文本记忆。 |

- 🗂️ **所有层级集中呈现** — 按会话浏览情景事件、语义事实、视觉记录与长期 `M_lt` 目录；点开任意 30 秒单元即可查看其描述、转写、关键帧与时间戳。
- 🕸️ **交互式图谱浏览** — 以节点-连线视图展示情景图谱与语义图谱；点击事件、事实或实体可查看描述、场景、关键语音、三元组、首次/末次出现时间，以及连接两张图谱的证据。
- ✏️ **就地修正记忆** — 编辑 30 秒情景记录并保存；更粗粒度的摘要、语义记忆、图谱与检索索引会自动重建，且支持回滚最近一次可回滚编辑。
- 🏷️ **重命名会话** — 当所连后端支持标题更新时，可修改会话标题而不影响底层媒体。
- 📦 **导入与导出** — 支持从已发布记忆版本导出单条记录，或将 `.json` / `.txt` 记忆文件（≤ 10 MiB，最多 1000 条记录）导入为新会话，并跟踪构建任务直至查询就绪。JSON 仅传输文本与结构化标注，不含媒体文件。
- 🎞️ **上传视频即可提问** — 拖入 MP4/MOV/WebM/MKV/AVI 片段（≤ 95 MiB），等待后端离线构建完整记忆后即可回放与提问。无需眼镜也能测试整条流水线。
- 🎨 **个性化阅读体验** — 所有页面共用明/暗主题、中/英文与三档字号设置，并按浏览器记忆。

> [!NOTE]
> 管理员模式会在当前浏览器标签页解锁编辑控件（默认本地口令：`lightmem-admin`，可通过 `window.__LIGHTMEM_ADMIN_CODE__` 配置）。后端的可编辑性、版本与幂等校验依然生效。

<div align="center">
  <img src="./figs/web_memory_studio.jpg" width="95%" alt="Memory Studio 界面：展示全局 M_lt 目录中各会话的 M_lt、情景、语义与视觉版本、活跃 Playground 会话入口及 Import Memory 导入按钮">
</div>

*Memory Studio（`/#/memory`）：集中查看活跃 Playground 会话与全局 `M_lt` 归档目录、导入文本记忆，并按会话打开各自的 `M_lt`、情景、语义与视觉版本。*

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./figs/graph_visualize_dark.png">
    <img src="./figs/graph_visualize.png" width="100%" alt="情景图谱按事件时间轴展开并显示实体，右侧为边宽体现支持度的语义事实图谱">
  </picture>
</div>

*双图并行展示。情景图谱按事件时间轴布局，选中事件即可展开相关实体；语义图谱保存稳定事实，连线粗细表示支持该关系的证据量。*

<table align="center">
  <tr>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="./figs/episodic_dark.png"><img src="./figs/episodic.png" width="100%" alt="展开后的情景事件：包含描述、视觉摘要、场景与视觉对象"></picture>
      <br><b>展开任意事件</b><br>描述、视觉摘要、场景<br>以及所含对象
    </td>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="./figs/graph_dark.png"><img src="./figs/graph.png" width="100%" alt="会话记忆记录：显示各层级计数、就绪状态与 JSON 导出按钮"></picture>
      <br><b>查看记忆记录</b><br>各层级数量、就绪标签<br>与一键 JSON 导出
    </td>
  </tr>
</table>

**回放与上传。** 已保存视频回放会保留播放进度与提问历史。对于新上传的视频，请等待完整视频记忆与检索索引构建完毕后再回放和提问。提问会基于会话已生成的记忆独立作答，不受当前播放进度影响；如需限定时段，可在问题中写明时间范围。实时采集仍基于截至当前已接收到的输入。

**记忆与证据更新。** 后端维护 `M_cur`、`M_st`、`M_lt` 及交互缓存。短期检索可结合词法与文本向量检索；查询携带时间约束与追问上下文；事件叙述优先于可选细节文本保留；图像证据附带采集时间与来源元数据。版本化快照确保在更新准备期间，查询仍稳定读取已发布的记忆状态。

页面流程与部署见[前端指南](src/clients/web/README.md)，配置见[后端指南](src/backend/README.md)，文件格式与任务状态见[导入导出契约](src/backend/docs/memory_import_export.md)。

---

<div id="architecture"></div>

## 🏗️ 工作原理

<div align="center">
  <img src="./figs/system_design.png" width="90%" alt="LightMem-Ego 系统设计">
</div>

```text
Rokid AI Glasses ─┐
                  ├─► Stream API ─► M_cur ─► M_st ─► M_lt ─► Retrieval ─► Answer + Evidence
Browser (web) ────┘                 current  short   long
```

| 记忆层 | 范围 | 示例 |
| :--- | :--- | :--- |
| **`M_cur`** 当前记忆 | 随画面实时更新的当前场景 | "我现在在看什么？" |
| **`M_st`** 短期记忆 | 近期微事件、动作与对话 | "她刚才跟我说了什么？" |
| **`M_lt`** 长期记忆 | 整合后的情景、习惯、偏好与语义事实 | "我周五通常做什么？" |

后端将每段会话切分为短事件锚点，并按锚点存储多模态证据。长期记忆层（`M_lt`）由 **EM²Mem**（EMNLP 2026 Findings，[arXiv:2609.00551](https://arxiv.org/abs/2609.00551)）构建：以事件为检索单元，通过情景图谱与语义图谱将整段会话关联起来。查询时，系统直接检索对齐好的事件级证据——画面描述、转写文本、关键帧、时间戳——而无需在推理阶段重新对齐零散片段。

<div align="center">
  <img src="./figs/em2mem_architecture.png" width="100%" alt="EM²Mem 架构：以事件为中心的多模态记忆模式、事件关联图谱构建与轻量检索">
</div>

*一张图看懂 EM²Mem。视频被切分为 30 秒事件锚点，每个锚点成为一个保存密集描述、转写、关键帧与元数据的记忆单元。情景图谱与语义图谱将这些单元连接起来，检索阶段直接从中读取有据证据，避免查询时重新对齐原始碎片。*

### 🧩 重构后的可插拔平台架构

架构重构将 LightMem-Ego 从单一流水线记忆应用升级为模块化、可插拔的多模态智能体研究平台：

```text
Clients (Rokid Glasses / Web / Video / CUA MCP)
    ─► Unified Protocols & Ingress   (src/protocols/, ingress/)
    ─► Session Services & Registries (services/, registries/, configs/)
    ─► Pluggable Agent Harness       (em2mem_online | api_stream | 外部 entry-point 插件)
    ─► Model Backbones               (OpenAI 兼容 VLM / 本地 vLLM / Gemini Live)
    ─► Unified Events & Memory Workspace
```

- **无需重造应用即可复现与接入其他论文：** 实现 Python `Harness` 契约（[`src/backend/contracts/harness.py`](src/backend/contracts/harness.py)），或在外部包中通过 `[project.entry-points."lightmem_ego.harnesses"]` 注册入口，即可直接复用眼镜/摄像头实时采集、视频回放、统一观测接入、SSE/WebSocket 流式推送与记忆 UI。
- **Playground 同源公平对比：** 在同一段视频或实时画面上独立切换 **Agent Harness**、**Input Source** 与 **Model**，界面控件与能力标签通过 `GET /v2/capabilities` 动态适配。
- **配置驱动的模型与 Profile 注册：** 新增 OpenAI 兼容 VLM、本地 vLLM 服务或原生流式模型时，只需在 [`configs/models/default_models.yaml`](configs/models/default_models.yaml) 与 [`configs/profiles/`](configs/profiles/) 注册，无需修改路由或前端代码。

<div align="center">
  <img src="./figs/web_playground.jpg" width="95%" alt="LightMem-Ego Playground 界面：支持独立选择 Agent Harness、Input Source 与模型，并动态展示当前后端能力标签">
</div>

*Playground 工作台：可在同一视频或实时流上独立切换 Agent Harness、Input Source 与模型，底部能力标签（`Visual understanding`、`Memory QA`、`Event retrieval`、`Memory editing`）会随所选后端自动变化。*

完整的扩展契约、插件入口与 API 参考详见 [`src/backend/docs/platform_v2_zh.md`](src/backend/docs/platform_v2_zh.md)。

---

<div id="results"></div>

## 📊 实验结果

### 端到端系统 — LightMem-Ego

> [!NOTE]
> 以下数据来自一个规模较小、刻意均衡的测试集——**5 段日常生活视频（总计约 45.7 分钟）上的 27 个查询（每个场景 9 个）**——采集自**论文使用的手机与眼镜客户端配置**。在开源版本中，手机端为运行在**手机浏览器**中的 Web 前端（调用手机自身摄像头和麦克风），原生 App 见[路线图](#roadmap)。这些数字用于衡量当前原型表现，而非公开榜单。结果报告自 [LightMem-Ego 论文](https://arxiv.org/abs/2607.11487)。

**检索准确率** — 检索记忆条目的 Recall@k 以及首个相关命中的 MRR：

| 场景 | R@1 | R@3 | R@5 | MRR |
| :--- | :---: | :---: | :---: | :---: |
| Object finding（物品查找） | 22.2 | 66.7 | 77.8 | 0.454 |
| Conversation recall（对话回顾） | 44.4 | 55.6 | 55.6 | 0.481 |
| Life summarization（生活总结） | 88.9 | 100.0 | 100.0 | 0.944 |
| **Overall（总计）** | **51.9** | **74.1** | **77.8** | **0.627** |

**回答准确率** — 日常场景经历问答：

| 场景 | LLM-Judge | Human |
| :--- | :---: | :---: |
| Object finding（物品查找） | 44.4 | 55.6 |
| Conversation recall（对话回顾） | 33.3 | 33.3 |
| Life summarization（生活总结） | 77.8 | 77.8 |
| **Overall（总计）** | **51.9** | **55.6** |

**延迟** — 两种客户端配置下的 P50 / P90：

| 阶段 | Phone P50 | Phone P90 | Glasses P50 | Glasses P90 |
| :--- | :---: | :---: | :---: | :---: |
| *短期记忆问答* | | | | |
| Retrieval（检索） | 76 ms | 131 ms | 44 ms | 87 ms |
| Time to first token（首字延迟） | 532 ms | 643 ms | 423 ms | 494 ms |
| Answer generation（回答生成） | 6.13 s | 10.11 s | 6.81 s | 9.14 s |
| **End-to-end（端到端）** | **6.42 s** | **10.34 s** | **6.95 s** | **9.31 s** |
| *长期记忆问答* | | | | |
| Retrieval（检索） | 2.99 s | 3.84 s | 3.06 s | 3.44 s |
| Time to first token（首字延迟） | 4.64 s | 5.44 s | 4.74 s | 5.07 s |
| Answer generation（回答生成） | 5.78 s | 9.56 s | 4.37 s | 9.16 s |
| **End-to-end（端到端）** | **10.57 s** | **13.93 s** | **8.61 s** | **13.60 s** |

*Glasses 列为眼镜端配置。短期查询保持近交互式延迟；长期查询以延迟换取更长的时间覆盖范围。*

### 长期记忆引擎 — EM²Mem

长期记忆层（`M_lt`）由 EM²Mem 构建。下表为 EM²Mem 论文报告的三个长视频与第一视角基准的平均准确率（%）：

| 方法 | EgoLifeQA | Ego-R1 Bench | Video-MME (L) |
| :--- | :---: | :---: | :---: |
| GPT-5 | 48.6 | 46.3 | 74.3 |
| HippoRAG | 59.6 | 56.0 | 52.1 |
| M3-Agent | 53.5 | 52.0 | 55.3 |
| Ego-R1 | 53.0 | 52.0 | 42.7 |
| WorldMM | 65.6 | 65.3 | 76.6 |
| **EM²Mem** | **66.0** | **67.7** | **76.8** |

与最强基线（相同评测设置下复现的 WorldMM）对比：

| 指标 | EM²Mem | WorldMM | 提升 |
| :--- | :---: | :---: | :---: |
| 单次查询平均延迟 | **98.21 s** | 459.00 s | 提速 4.67× |
| 评测总挂钟时间 | **6,138 s** | 229,502 s | 提速 37.4× |
| 总 Token 消耗 | **15.27M** | 42.03M | 减少 63.7% |

EM²Mem 将多模态对齐与图谱组织前移到离线记忆构建阶段，因此推理时可直接读取预构建的事件索引记忆单元，无需重新对齐孤立片段。完整的分类别表格见 [EM²Mem 研究 README](research/em2mem/README.md#reported-results)；在线后端详情见[后端 README](src/backend/README.md#results)。

---

<div id="comparison"></div>

## 🆚 对比其他系统

代表性商业助手、纯文本记忆系统与第一视角多模态助手的能力对比（基于公开描述，而非实测性能）：

| 系统 | 平台与输入 | 实时音视频流 | 当前/短期多模态记忆 | 长期情景记忆 | 长期语义记忆 | 带时间戳证据 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| ChatGPT Memory | 文本对话 | — | — | — | Partial | — |
| Mem0-style memory | 文本与智能体记忆 | — | Partial | — | ✓ | Partial |
| Memories.ai | 视频归档与视觉记忆 | Partial | Partial | ✓ | Partial | Partial |
| Gemini Live | 手机 | ✓ | Partial | — | — | — |
| Ray-Ban Meta AI Glasses | 眼镜 | Partial | Partial | — | — | — |
| Vinci | 手机或可穿戴相机 | ✓ | ✓ | Partial | Partial | Partial |
| VisualClaw | 流式视频 + Agent 工作台 | Partial | Partial | — | Partial | Partial |
| VisionClaw | 智能眼镜 | ✓ | Partial | — | — | Partial |
| Egocentric Co-Pilot | 智能眼镜 + Web Agent | ✓ | ✓ | Partial | Partial | Partial |
| EgoButler | AI 眼镜第一视角音视频 | Partial | Partial | Partial | Partial | ✓ |
| **LightMem-Ego** | **手机与眼镜风格客户端** | **✓** | **✓** | **✓** | **✓** | **✓** |

**✓** 作为显式一等组件实现 · **Partial** 有限、隐式、离线、会话级或模态受限 · **—** 未明确支持或未公开描述。改编自 [LightMem-Ego 论文](https://arxiv.org/abs/2607.11487)。*Phone 为论文评测客户端——开源客户端为浏览器前端与 Rokid AI 眼镜 App。*

---

<div id="repository-layout"></div>

## 📦 仓库结构

| 路径 | 内容说明 | 文档 |
| :--- | :--- | :--- |
| [`configs/`](configs/) | 声明式模型、Harness、设备与 Profile 注册配置（`models/`、`harnesses/`、`devices/`、`profiles/`、`app.yaml`） | [`default_models.yaml`](configs/models/default_models.yaml) |
| [`src/protocols/`](src/protocols/) | 跨端统一的观测、会话与事件协议定义 | — |
| [`src/backend/`](src/backend/) | 模块化 FastAPI 平台服务（`api/`、`ingress/`、`services/`、`registries/`、`contracts/`、`harnesses/`、`storage/`）及 EM²Mem Online Workers | [README](src/backend/README.md) · [平台指南](src/backend/docs/platform_v2_zh.md) |
| [`src/clients/web/`](src/clients/web/) | Web 平台前端（首页、Playground、Memory Studio、Scenarios、Devices、回放/上传、图谱、编辑与导入导出） | [README](src/clients/web/README.md) |
| [`src/clients/glasses/rokid/`](src/clients/glasses/rokid/) | Rokid AI 眼镜 Android 应用（Kotlin、Jetpack Compose、CameraX） | [README](src/clients/glasses/rokid/README.md) |
| [`src/mcp/`](src/mcp/) | CUA MCP Server（`lightmem_mcp`）、`DesktopCaptureBridge`、客户端配置与跨任务演示 | [README](src/mcp/README.md) |
| [`research/em2mem/`](research/em2mem/) | 离线 EM²Mem 研究实现、预处理与评测代码 | [README](research/em2mem/README.md) |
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

如果 LightMem-Ego 对你有帮助，请引用我们的论文：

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

LightMem-Ego 受益于记忆增强智能体、第一视角多模态理解与可穿戴 AI 助手领域的诸多研究工作。感谢所有参与系统研发与协作的贡献者。

---

<div id="license"></div>

## ⚖️ 许可证

本项目基于 [MIT License](LICENSE) 开源。

---

<div id="privacy"></div>

## 🔐 隐私说明

LightMem-Ego 会处理摄像头画面、麦克风音频、转写文本以及生成的记忆数据。本项目面向研究与演示发布；如需用于生产环境，请自行补充 HTTPS、访问控制、静态加密、数据留存/删除策略与明确的用户知情同意。运行时媒体与记忆数据仅写入本地被 Git 忽略的目录。

---

<div id="star-history"></div>

## ⭐ Star History

<p align="center">
  <a href="https://github.com/zjunlp/LightMem-Ego"><img src="https://img.shields.io/github/stars/zjunlp/LightMem-Ego?style=social" alt="GitHub Stars"></a>
</p>

<div align="center">
  <a href="https://star-history.com/#zjunlp/LightMem-Ego&Date"><img src="https://api.star-history.com/svg?repos=zjunlp/LightMem-Ego&type=Date" width="70%" alt="Star history chart"></a>
</div>
