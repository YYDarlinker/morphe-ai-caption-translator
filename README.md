# Anchored AI Captions

Translate YouTube subtitles in real time with your own OpenAI-compatible API. Anchored AI Captions is an independent, open-source patch bundle for regular videos, fullscreen playback and Shorts. It requires an available subtitle track and does not transcribe audio.

[中文说明](docs/README.zh-CN.md) · [Add to Morphe](https://morphe.software/add-source?github=YYDarlinker/morphe-ai-caption-translator) · [Releases](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases) · [Report a problem](https://github.com/YYDarlinker/morphe-ai-caption-translator/issues)

## Requirements

**Breaking toolchain upgrade.** v2.0.0 builds and runs with **Morphe Patcher 2.6.0**. Use **Morphe Manager 2.8.0+** or **Morphe Desktop 2.4.0+**. Manager 2.7.x and earlier are unsupported.

Pair [official Morphe Patches 2.4.0](https://github.com/MorpheApp/morphe-patches/releases/tag/v2.4.0) with an original YouTube APK for **21.30.216 (stable)** or **21.47.483 (experimental)**. Both combinations have been verified with Desktop 2.4.0 `--validate` and on-device testing. See the [compatibility guide](docs/COMPATIBILITY.md) for the validation scope.

<a id="ai-caption-translator"></a>

## Captions and settings

- Use YouTube’s native **Auto-translate** menu and the official Captions patch to choose the target language. Original tracks and existing subtitles in the selected language display without calling the translation service. Uploaded subtitles retain their authored line breaks.
- Customize the size and background opacity of the independent caption box. It uses a 180 ms glyph transition and adjusts to the Shorts comments sheet.
- Long-press and drag the caption box to reposition it. Captions automatically move clear of the bottom progress bar and player controls when they appear and return to the saved position when they hide.
- Rounded Morphe-style settings dialogs support inline profile switching, renaming and removal. Configure an API endpoint, key and model per profile. Settings are available in 14 languages.

## Install or upgrade

1. Use a supported version of [Morphe Manager](https://github.com/MorpheApp/morphe-manager/releases/tag/v2.8.0) or [Morphe Desktop](https://github.com/MorpheApp/morphe-desktop/releases/tag/v2.4.0). Enable Expert mode in Manager.
2. Add this repository as a patch source alongside official Morphe Patches. In Manager use the add-source link above or paste the repository URL under **Patch sources → Add → Remote**. In Desktop you can select the release `.mpp` directly.
3. Select a matching original YouTube APK. Keep the compatible official patch selection, including **Captions**, and add **AI caption translator**. Avoid overlapping caption add-ons. Follow Morphe’s signing, installation and GmsCore instructions for the selected patches.
4. When updating over **1.6.2**, reuse the app package and signing key and keep app data. Existing settings and Android Keystore-encrypted API keys migrate automatically without data loss.

Open **YouTube → Settings → Morphe → Video → AI caption translation**. Enter your endpoint, key and model, then use **Test API**. Enable AI captions and select **Auto-translate → your target language** in the video’s caption menu. Turning AI captions off restores YouTube’s native caption rendering.

## Costs and privacy

Translation sends subtitle text and limited context to your configured chat-completion provider. Translation and prefetch can consume paid tokens. Check your provider’s prices and usage limits before enabling them. Latency and quality depend on the source subtitles, network and provider.

Keys are encrypted locally using Android Keystore. Review diagnostic exports before sharing them. Even with credentials redacted, exports can include video identifiers, subtitle text, provider responses and endpoint information.

## Available patches

The table below describes the latest published bundle.

<!-- PATCHES_START EXPANDED -->
> **[v2.0.0](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/tag/v2.0.0)**&nbsp;&nbsp;•&nbsp;&nbsp;`main`&nbsp;&nbsp;•&nbsp;&nbsp;1 patch total
<details open>
<summary>📦 YouTube&nbsp;&nbsp;•&nbsp;&nbsp;1 patch</summary>
<br>

**🎯 Supported versions:**

| 🧪&nbsp;21.47.483 | 🧪&nbsp;21.45.82 | 🧪&nbsp;21.44.528 | 🧪&nbsp;21.43.523 | 🧪&nbsp;21.42.241 | 🧪&nbsp;21.41.525 | 21.30.216 | 21.28.208 | 21.23.492 | 21.20.405 | 21.16.256 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |

| 💊&nbsp;Patch | 📜&nbsp;Description | ⚙️&nbsp;Options |
|----------|----------------|-----------|
| [AI caption translator](#ai-caption-translator) | Translates the selected YouTube Auto-translate language in real time through your OpenAI-compatible API. |  |

</details>

<!-- PATCHES_END -->

## Development and license

See the [development guide](docs/DEVELOPMENT.md), [release process](docs/RELEASING.md), [contributing guide](CONTRIBUTING.md) and [release history](CHANGELOG.md).

Anchored AI Captions is independently maintained by YYDarlinker and is unaffiliated with Morphe. Licensed under [GPLv3](LICENSE) with the retained [NOTICE](NOTICE). Morphe is referenced for compatibility.
