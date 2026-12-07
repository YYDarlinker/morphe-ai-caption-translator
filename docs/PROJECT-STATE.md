# Morphe settings migration and composition

This branch targets Morphe Patches 2.5.0 and 2.6.0-dev.2. It builds with Gradle 9.9.3, the Morphe patches plugin 2.2.0, Patcher 2.8.2 and Android SDK 36 for the extension. SDK 36 retains the Android APIs used by the existing Robolectric tests.

Plugin 2.2.0 writes an index at `META-INF/morphe/patch-classes` and ships the patch classes as JVM bytecode and Android DEX. Desktop 2.6.3 and Manager 2.10.2 ship Patcher 2.8.2. In that Patcher release, the Desktop loader enumerates the class entries and the Manager loader enumerates the same entries and loads their DEX counterparts. The archive check verifies both forms for all four indexed classes. Manager compatibility was checked against its stable loader and the built archive.

## Settings and playback

- The settings patch writes `morphe_addon_prefs.xml` during execution. Morphe inserts `ai_caption_settings_screen` in **Playback → Captions**, immediately after `morphe_captions_presentation`, in all three icon variants. The child uses `cap_ai_title` and `cap_ai_summary` and has no icon.
- The merge replaces declarations for the AI screen key and preserves other add-ons. The stock settings fixture receives the page in both settings fragments. Existing Morphe templates, including empty templates, suppress the stock fallback.
- Morphe's search index traverses the AI screen, indexes its titled settings and records its key in the navigation path.
- Native draw suppression follows a displayed AI caption. Turning off AI captions, retiring the track or player, and failed display give control back to the native renderer. The dev bundle's NekoCap session suspends the AI overlay until the community caption layer releases the display.
- The track bridge verifies that the model initializer and manual selection share the committed-track dispatcher. This supports the new initializer shape in 21.49.124. The Timed Text hook observes the same Cronet engine and URL through the official cookie wrapper. The flyout hook retains the official panel and updated insertion index.
- The independent settings dialog uses the selected locale for action direction and start/end spacing. The migration paths for 1.6.2 and 2.0.1 retain profile data and the AES-GCM Keystore alias.

## Verification on 2026-12-07

The local candidate run passed 93 translation-core and 157 extension JVM tests with zero failures, errors or skips. This run covered the 135-row display timeline, the original replay fixtures, settings migration, subtitle placement and the glyph-transition replay. Python verification, the 14 locale catalogs, the three settings resource fixtures and `:patches:buildAndroid` passed.

| Original YouTube APK | Official bundle | Desktop 2.6.3 `--validate` and APK rebuild | Settings XML | DEX audit |
| --- | --- | --- | --- | --- |
| 21.35.448 | 2.5.0 | Pass | 3 of 3 | Pass |
| 21.47.483 | 2.5.0 | Pass | 3 of 3 | Pass |
| 21.35.448 | 2.6.0-dev.2 | Pass | 3 of 3 | Pass |
| 21.49.124 | 2.6.0-dev.2 | Pass | 3 of 3 | Pass |

Each Desktop run selected Captions, Shorts autoplay, Mark as watched, Autoplay control and AI caption translator. The official-only Hold gesture control on 21.49.124 reproduced two matches for the dev bundle's `InlinePlaybackLifecycleControllerFingerprint` under `--validate`. Android device testing remains open.

The frozen candidate is `build/verification/morphe-25-addon-final/patches-2.0.1.mpp` (481,472 bytes), SHA-256 `c48bb09be82906bf2ffe50ba23158f3b8c132a516d35d1efc1faf912fa970504`. The Gradle and Python summary is under `validation/runs/morphe-25-addon-final/`. The four Desktop reports, decoded XML variants and DEX audits are under `work/upstream-2.5/final-matrix/`.
