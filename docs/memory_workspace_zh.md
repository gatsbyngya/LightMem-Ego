<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/lockup_compact_omni_v3_dark.png">
    <img src="../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="memory_workspace.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

# 🧠 记忆工作台

回答质量取决于背后的记忆质量，因此 Web UI 内置了一个记忆工作台：打开同一批会话，即可查看存了什么、修正错误内容，以及导入导出记忆。

一次 Web 构建同时提供首页上的四个模块，以及记忆浏览和视频回放两个直达入口。详见 [Harness 与部署指南](../src/backend/docs/platform_v2_zh.md)。

> [!TIP]
> **第一次打开应该点哪个页面？**
> - **浏览器摄像头/麦克风实时采集与问答：** 打开 **`/#/collect`**。
> - **上传或回放已保存视频：** 打开 **`/history-demo/`**。
> - **独立记忆归档（图谱、编辑、JSON/TXT 导入导出）：** 打开 **`/memories/`**。*（相比之下，**`/#/memory`** 会将当前活跃的 Playground 会话与历史归档目录并列展示。）*
> - **试用内置样例或对比不同后端：** 打开 **`/#/playground`**。这里的 **Harness** 指可插拔的运行时/记忆策略（例如 `em2mem_online` 对应 LightMem-Omni 三层记忆流水线，或 Gemini Live 等模型直连流式模式）；`/#/scenarios` 中的 **cockpit（座舱）** 是可选的多视角模拟驾驶预设。注意：`mock-vlm` 可离线零成本运行，**Gemini Live** 需要 `GEMINI_API_KEY`，**StreamHarness** 需要安装可选的外部包 `streamharness`。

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
  <img src="../figs/web_memory_studio.jpg" width="95%" alt="Memory Studio 界面：展示全局 M_lt 目录中各会话的 M_lt、情景、语义与视觉版本、活跃 Playground 会话入口及 Import Memory 导入按钮">
</div>

*Memory Studio（`/#/memory`）：集中查看活跃 Playground 会话与全局 `M_lt` 归档目录、导入文本记忆，并按会话打开各自的 `M_lt`、情景、语义与视觉版本。*

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/graph_visualize_dark.png">
    <img src="../figs/graph_visualize.png" width="100%" alt="情景图谱按事件时间轴展开并显示实体，右侧为边宽体现支持度的语义事实图谱">
  </picture>
</div>

*双图并行展示。情景图谱按事件时间轴布局，选中事件即可展开相关实体；语义图谱保存稳定事实，连线粗细表示支持该关系的证据量。*

<table align="center">
  <tr>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="../figs/episodic_dark.png"><img src="../figs/episodic.png" width="100%" alt="展开后的情景事件：包含描述、视觉摘要、场景与视觉对象"></picture>
      <br><b>展开任意事件</b><br>描述、视觉摘要、场景<br>以及所含对象
    </td>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="../figs/graph_dark.png"><img src="../figs/graph.png" width="100%" alt="会话记忆记录：显示各层级计数、就绪状态与 JSON 导出按钮"></picture>
      <br><b>查看记忆记录</b><br>各层级数量、就绪标签<br>与一键 JSON 导出
    </td>
  </tr>
</table>

**回放与上传。** 已保存视频回放会保留播放进度与提问历史。对于新上传的视频，请等待完整视频记忆与检索索引构建完毕后再回放和提问。提问会基于会话已生成的记忆独立作答，不受当前播放进度影响；如需限定时段，可在问题中写明时间范围。实时采集仍基于截至当前已接收到的输入。

**记忆与证据更新。** 后端维护 `M_cur`、`M_st`、`M_lt` 及交互缓存。短期检索可结合词法与文本向量检索；查询携带时间约束与追问上下文；事件叙述优先于可选细节文本保留；图像证据附带采集时间与来源元数据。版本化快照确保在更新准备期间，查询仍稳定读取已发布的记忆状态。

页面流程与部署见[前端指南](../src/clients/web/README.md)，配置见[后端指南](../src/backend/README.md)，文件格式与任务状态见[导入导出契约](../src/backend/docs/memory_import_export.md)。
