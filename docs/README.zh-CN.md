# Anchored AI Captions

使用你自己的 **OpenAI 兼容 API** 实时翻译 YouTube 已有字幕。Anchored AI Captions 是独立维护、兼容 Morphe 的开源补丁包，适用于普通视频、全屏和 Shorts。视频必须有可用字幕，本项目不做音频转写。

[English](../README.md) · [添加到 Morphe](https://morphe.software/add-source?github=YYDarlinker/morphe-ai-caption-translator) · [下载补丁](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases) · [反馈问题](https://github.com/YYDarlinker/morphe-ai-caption-translator/issues)

## v2.0.0 版本要求

**重大工具链变更。** v2.0.0 的构建与运行环境升级至 **Morphe Patcher 2.6.0**，最低要求 **Morphe Manager 2.8.0+** 或 **Morphe Desktop 2.4.0+**。Manager 2.7.x 及更早版本不兼容。

搭配[官方 Morphe Patches 2.4.0](https://github.com/MorpheApp/morphe-patches/releases/tag/v2.4.0)，使用原版 YouTube **21.30.216（稳定）**或 **21.47.483（实验）** APK。两组均通过 Desktop 2.4.0 的 `--validate`，维护者也报告两组通过真机实测。验证范围见[兼容说明](COMPATIBILITY.md)。

## 字幕与设置

- 跟随 YouTube 原生「自动翻译」菜单和官方 Captions 补丁选择目标语言。直接选择源字幕，或视频已提供目标语言字幕时，不调用翻译 API。上传字幕保留作者排版。
- 独立字幕框支持自定义字号和背景透明度，字形过渡为 180 ms。Shorts 打开评论区时，字幕随可用视频视口调整。
- 长按字幕框即可自由拖动。字幕自动避让显示中的播放器底部进度条和控制栏，控件隐藏后回到保存的位置。
- 设置采用 Morphe 风格的圆角弹窗，支持在方案列表中直接切换、重命名和删除。各方案可分别配置 API 地址、密钥与模型，设置界面支持 14 种语言。

## 安装与升级

1. 使用兼容版本的 [Morphe Manager](https://github.com/MorpheApp/morphe-manager/releases/tag/v2.8.0) 或 [Morphe Desktop](https://github.com/MorpheApp/morphe-desktop/releases/tag/v2.4.0)。使用 Manager 时启用「专家模式」。
2. 将本仓库添加为补丁源，并保留官方 Morphe Patches。在 Manager 中可使用上方链接，或在「补丁源 → 添加 → 远程」粘贴仓库地址。Desktop 可直接选用发行版的 `.mpp`。
3. 选择匹配的原版 YouTube APK，保留兼容的官方补丁组合（含 **Captions**），并选择本源的 **AI caption translator**。避免叠加功能重叠的字幕补丁。按 Morphe 指引完成签名、安装及所需的 GmsCore 配置。
4. 从 **1.6.2** 覆盖升级时，沿用应用包名及签名密钥，并保留应用数据。现有设置及 Android Keystore 加密的 API Key 会自动无损迁移。

打开「YouTube → 设置 → Morphe → 视频 → AI 字幕翻译」，填写 API 地址、密钥和模型，点击「测试 API」。开启 AI 字幕后，在视频字幕菜单中选择「自动翻译 → 目标语言」。关闭 AI 字幕即可恢复 YouTube 原生绘制。

## 费用与隐私

翻译会将字幕及有限上下文发送给你配置的聊天补全服务商。翻译和预取会消耗 token，可能产生费用。启用前请核对价格和用量限制。翻译质量与等待时间取决于源字幕、网络及服务商。

API 密钥使用 Android Keystore 在本地加密。分享诊断前先检查内容。即使凭据已脱敏，诊断仍可能包含视频标识、字幕、服务商响应及端点信息。

## 开发与许可

[开发指南](DEVELOPMENT.md) · [发布流程](RELEASING.md) · [贡献指南](../CONTRIBUTING.md) · [更新记录](../CHANGELOG.md)

Anchored AI Captions 由 YYDarlinker 独立维护，与 Morphe 官方无隶属关系。项目按 [GPLv3](../LICENSE) 发布并保留 [NOTICE](../NOTICE)。Morphe 名称仅用于说明兼容性。
