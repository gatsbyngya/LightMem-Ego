<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../figs/lockup_compact_omni_v3_dark.png">
    <img src="../../figs/lockup_compact_omni_v3.png" width="420" alt="LightMem-Omni">
  </picture>
</div>

<p align="center">
  <a href="../../README_zh.md">← 返回 LightMem-Omni</a> &nbsp;·&nbsp;
  <a href="../../README_zh.md#quick-start">快速开始</a> &nbsp;·&nbsp;
  <a href="glasses.md"><b>English</b></a> &nbsp;·&nbsp; <b>简体中文</b>
</p>

# 👓 场景指南：Rokid AI 眼镜

**Rokid AI 眼镜**客户端将全天候、免提的第一视角记忆带到可穿戴硬件上。它通过标准 Android API（`CameraX`、`AudioRecord`、Jetpack Compose）直接在眼镜端采集第一视角画面与麦克风音频，经 HTTP 上传至 LightMem-Omni 后端，并将基于记忆的有据回答显示在眼镜 HUD 上。不方便说话时，也可以在网页端加入同一个实时会话，改用文字提问。

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="../../src/clients/glasses/rokid/assets/glass_1_01.png" width="250" alt="在 Rokid AI 眼镜上提问">
      <br><b>Rokid AI 眼镜免提使用</b><br>支持语音提问或预设问题
    </td>
    <td align="center" width="50%">
      <img src="../../src/clients/glasses/rokid/assets/demo_slide7_cropped_for_emnlp_01.png" width="250" alt="基于真实场景记忆的回答">
      <br><b>基于记忆的有据回答</b><br>时间戳 + 视觉证据
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="../../src/clients/glasses/rokid/assets/frontend_rokid.png" width="620" alt="在网页端针对同一实时会话输入文字提问">
      <br><b>网页端共享同一会话</b><br>不便说话时可直接打字提问
    </td>
  </tr>
</table>

## 📦 安装与连接后端

> [!NOTE]
> 若要连接自托管后端，请先按主 README 的[快速开始](../../README_zh.md#quick-start)启动后端服务。

### 方式 1 — 体验官方演示服务器（预编译 APK）

从 [v1.0.0 release](https://github.com/zjunlp/LightMem-Omni/releases/download/v1.0.0/app-release.apk) 下载 `app-release.apk`，通过 ADB 安装：

```bash
adb devices                       # 确认已识别到眼镜设备
adb install -r app-release.apk
```

> [!WARNING]
> 发布的 `app-release.apk` 在编译时已写死指向我们的演示服务器（`https://lightmem-omni.zjukg.cn/api`），**运行时无法切换到自托管后端**。

### 方式 2 — 连接自托管后端（从源码编译）

需要安装与项目 Android Gradle Plugin 兼容的 JDK 及 Android SDK（或 Android Studio）。

1. 修改 [`LightMemOmniConfig.kt`](../../src/clients/glasses/rokid/app/src/main/java/cn/zjukg/lightmem/glass/lightmem_omni/LightMemOmniConfig.kt) 中的 `API_BASE_URL`，将其改为你的自托管后端地址。
2. 编译并安装 debug APK：

```bash
cd src/clients/glasses/rokid
./gradlew assembleDebug        # Windows: .\gradlew.bat assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

> [!WARNING]
> Release 构建需要签名 keystore，仓库**未**包含该文件——开箱仅支持 debug 构建。

## 🕹️ 快捷操作参考

在眼镜启动器中打开应用，或通过 ADB 启动（`adb shell monkey -p cn.zjukg.lightmem.glass 1`）。

| 操作 | 功能 |
| :--- | :--- |
| 触控板，单指长按 | 开始或停止实时采集会话。 |
| 触控板，单指单击（运行中） | 发送当前选中的预设问题。 |
| 触控板，单指双击 | 切换到下一个预设问题。 |
| 触控板，双指长按 | 当回答有多页时，翻到下一页。 |
| 镜腿实体按键（运行中） | 开始录制语音问题；再次按下停止并提交。 |

> [!TIP]
> **网页协同模式：** 打开网页端（如 `http://localhost:8080/#/devices` 或 `/#/collect`），选择 **Rokid** 模式*（不要选 **Rokid RTMP**，该模式用于测试其他功能）*，即可加入眼镜端正在运行的同一实时会话并打字提问。

## 🔗 相关文件与文档

- 完整 Android 工程说明、界面指引、权限与配置表：[`src/clients/glasses/rokid/README.md`](../../src/clients/glasses/rokid/README.md)
- 设备 Profile 配置：[`configs/devices/rokid.yaml`](../../configs/devices/rokid.yaml)
- 后端部署与快速开始：[`README_zh.md#quick-start`](../../README_zh.md#quick-start)
