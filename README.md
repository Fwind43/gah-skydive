# gah-skydive

[GenericAgent-Harness](https://github.com/Fwind43/GenericAgent-Harness) 的 Live 插件（插件名 `skydive`）：把屏幕画面和麦克风声音交给会话主模型，用文字或语音指挥它操作电脑，并在一个置顶小浮窗里看到它的最新回复。

它是 harness 内置 `ga-live` 插件的独立发行版，功能相同，单独放一个仓库是为了不等 harness 发版就能更新。

A standalone build of the GenericAgent-Harness `ga-live` plugin (plugin name `skydive`): it feeds screen frames and microphone audio to the chat model so you can steer a computer-control task by text or voice, and shows the newest reply in a small always-on-top window. Chinese documentation follows; the plugin UI is bilingual.

## 功能

- **电脑控制任务**：在输入框「＋」菜单里启动，由会话主模型用 GA 工具执行你的文字和语音指令。
- **音画直送**：默认每轮把画面和音频直接交给会话主模型；也可以单独选一个视觉模型，或开启持续观察。
- **回复浮窗**（仅 Windows）：Live 运行期间在主屏幕右下角显示正在生成的回复，说完后换成完整回复。浮窗鼠标可穿透、不抢焦点、不会被录进画面；不能拖动，不需要时在插件设置里关闭。

## 要求

- GenericAgent-Harness **0.1.54**（开发和测试所用的版本；依赖其中内置的 `ga-steer` 与 `run-queue`）。
- 系统里能找到 [FFmpeg](https://ffmpeg.org/)。
- 回复浮窗只在 Windows 上出现；其他系统下插件其余功能不受影响。

## 安装

1. **先停用内置的 GA Live**（设置 → 插件 → `ga-live`）。两者提供同一个能力 `ga-live.mode`，不能同时启用。
2. 设置 → 插件 → 「导入」→ Git 地址，填入：

   ```
   https://github.com/Fwind43/gah-skydive.git
   ```

   想固定版本可以在「分支/标签」里填 `v0.9.0`。也可以在插件市场里找到本仓库后安装。
3. 启用 `skydive`。

## 更新

再导入一次同一个地址，并勾选「覆盖同名的已停用用户插件」；如果提示要先停用，就先停用 `skydive` 再导入，完成后重新启用。插件市场在仓库的 `plugin.toml` 版本号变大时会提示有更新。

## 设置

| 设置项 | 默认 | 说明 |
| --- | --- | --- |
| `video` | `screen` | 画面来源：`screen` 屏幕、`camera` 摄像头，或摄像头设备名 |
| `audio` | `default` | 音频输入：`default` 默认设备、`none` 不录音，或设备名 |
| `demo` | `false` | 演示模式：使用合成测试画面，不占用设备 |
| `overlay` | `true` | Live 运行时显示置顶回复浮窗（Windows） |

## 开发

前端源码在 `src/`，`client.js` 是构建产物，不要手改。在 GenericAgent-Harness 检出目录里重建：

```
cd <GenericAgent-Harness>/frontend
node build-plugins.mjs <本仓库路径>
```

测试需要一个能 `import ga_harness` 的 Python 环境（例如 GenericAgent-Harness 检出目录的虚拟环境），在本仓库根目录运行：

```
python -m pytest tests -q
```

## 来源与许可

`capture.py` 与 `reader.py` 改编自 [lsdefine/GenericAgent](https://github.com/lsdefine/GenericAgent) 的 `plugins/ga_live`（MIT），其许可证原文见 `LICENSE.GenericAgent`。
