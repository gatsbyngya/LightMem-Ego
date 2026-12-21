<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/lockup_compact_omni_v3_dark.png">
    <img src="../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../README.md">← Back to LightMem-Omni</a> &nbsp;·&nbsp;
  <b>English</b> &nbsp;·&nbsp; <a href="memory_workspace_zh.md"><b>简体中文</b></a>
</p>

# 🧠 Memory Workspace

An answer is only as good as the memory behind it, so the web UI ships a memory workspace: the same sessions, opened up — so you can see what was stored, fix what is wrong, and move memory in and out.

One Web build serves the four modules on Home and two direct links to memory and replay. See the [Harness and deployment guide](../src/backend/docs/platform_v2.md).

> [!TIP]
> **Which page should I open first?**
> - **Live browser camera/mic capture & Q&A:** open **`/#/collect`**.
> - **Upload or replay a saved video:** open **`/history-demo/`**.
> - **Standalone memory archive (graphs, editing, JSON/TXT import/export):** open **`/memories/`**. *(By contrast, **`/#/memory`** shows active Playground sessions side-by-side with the archived catalog.)*
> - **Try built-in samples or compare backends:** open **`/#/playground`**. A **Harness** is simply a pluggable runtime/memory strategy (e.g., `em2mem_online` for LightMem-Omni's three-tier memory pipeline, or direct model streaming such as Gemini Live); the **cockpit** preset in `/#/scenarios` is an optional multi-view simulated driving demo. Note that `mock-vlm` works offline at zero API cost, whereas **Gemini Live** requires `GEMINI_API_KEY` and **StreamHarness** requires the optional external `streamharness` package.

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
  <img src="../figs/web_memory_studio.jpg" width="95%" alt="Memory Studio: global M_lt catalog listing sessions with M_lt, episodic, semantic and visual versions, active Playground sessions switcher, and Import Memory entry">
</div>

*Memory Studio (`/#/memory`): inspect active Playground sessions alongside the global `M_lt` catalog, import text memories, and open any session's `M_lt`, episodic, semantic and visual versions.*

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../figs/graph_visualize_dark.png">
    <img src="../figs/graph_visualize.png" width="100%" alt="The episodic graph laid out as an event timeline with entities expanded, beside the semantic graph of facts with support-weighted edges">
  </picture>
</div>

*Both graphs at once. The episodic graph lays a session out as an event timeline, and selecting an event expands its entities; the semantic graph holds the stable facts, with edge width showing how much evidence supports each relation.*

<table align="center">
  <tr>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="../figs/episodic_dark.png"><img src="../figs/episodic.png" width="100%" alt="An episodic event opened to its description, visual summary, scene and visual objects"></picture>
      <br><b>Open any event</b><br>Description, visual summary, scene,<br>and the objects it contains
    </td>
    <td align="center" width="50%">
      <picture><source media="(prefers-color-scheme: dark)" srcset="../figs/graph_dark.png"><img src="../figs/graph.png" width="100%" alt="Session memory records with per-tier counts, readiness tags and a JSON export button"></picture>
      <br><b>Read the records</b><br>Per-tier counts, readiness,<br>and one-click JSON export
    </td>
  </tr>
</table>

**Replay and upload.** Saved-video playback preserves its position and question history. For a new video upload, wait for the full-video memory and retrieval indexes to finish, then replay and ask. Questions use the session's generated memories independently of playback position; include a time range in the question when needed. Live capture continues to use the input received so far.

**Memory and evidence updates.** The backend retains `M_cur`, `M_st`, `M_lt`, and the interaction cache. Short-term retrieval can combine lexical and text-vector search; queries carry time constraints and follow-up context; event narratives are preserved before optional detail text; image evidence carries capture times and source metadata. Versioned snapshots keep queries on a published memory state while an update is being prepared.

See the [frontend guide](../src/clients/web/README.md) for page workflows and deployment, the [backend guide](../src/backend/README.md) for configuration, and the [import/export contract](../src/backend/docs/memory_import_export.md) for file formats and task states.
