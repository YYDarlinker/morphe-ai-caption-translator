# Project state

## Mirror sync v2.1 candidate

- **Wave 0** upgraded the local toolchain to Gradle 9.9.4, `software.morphe.patches` 2.3.1 and Patcher 2.9.0. Morphe Desktop 2.7.0 and Manager 2.11.0 are the supported minimums for the candidate bundle.
- **Wave 1** adopted appearance option B. The AI overlay mirrors Morphe caption appearance when the host capability is present and exposes the mirrored settings in Morphe. The independent AI style remains available outside the mirrored mode.
- **Wave 2** completed the primary-track loop for #6499. Official logical-primary requests, committed native selection and revision-scoped Timed Text observation agree on the primary track. The second row follows the official bilingual preference and samples raw original or strictly matched authored tracks independently of AI pagination.
- **Wave 3** uses the portrait display orientation and the official ordinary viewport formula for Watch, including the 13sp floor. The third acquisition layer first consumes Morphe's matching published timed output. An official reservation receives 1.5 seconds to publish its first matching cue. A timeout closes the attempt for that playback selection. An unclaimed target can use the version-specific cancellable Morphe translator in playback-window batches. The strict fallback requires a matching generated rendition or explicit translation permission, preserves `tlang` and the original signed query, and makes one Cronet request with a translated-only cache. Caption or player changes revoke auxiliary publication. The AI primary stays independent of acquisition. With AI off, the bridge retains native selection and CC intent for immediate re-enabling and the flyout scans its marker in place.

### Wave 3 verification

The offline `wave3-final-candidate` run passed 93 translation-core and 206 extension JVM tests with zero failures, errors or skips. The 135-row pagination replay and the 135-row bilingual primary-line replay matched every expected row. The 49 Python contract tests, 14 locale catalogs, source and compiled package boundaries, 29 host ABI methods, Manager DEX packaging, published metadata check and credential scan passed. The final receipt and JUnit XML are under `validation/runs/wave3-final-candidate/`.

The frozen candidate is `build/verification/wave3-final-candidate/patches-2.0.3.mpp` (531,308 bytes), SHA-256 `a72dcd761e8ee52245ab4a9421cedfe6b854d32aa2661bba7b993ec111964b6d`. Desktop 2.7.0 used these same bytes to validate and rebuild both compositions. The inputs, reports and audit logs are under `work/upstream-2.6/wave3-composition/`.

| Official MPP on YouTube 21.35.448 | Desktop `--validate` and APK rebuild | Settings XML variants | `:patches:auditComposition` |
| --- | --- | --- | --- |
| 2.6.0 | Pass | 3 of 3 | Pass |
| 2.7.0-dev.6 | Pass | 3 of 3 | Pass |

The three independent settings fallback fixtures also passed with the frozen candidate. They cover an absent configuration, a custom configuration and an existing loopback allowance.

### Wave 4 device fixes and composition

Parsed original tracks survive selection revisions within the same video and player owner. Bilingual rows share the caption anchor, and bottom-control animation moves the measured stack by translation. Automatic placement uses the current native window when a trustworthy anchor is available and otherwise uses Watch, fullscreen and Shorts defaults. Engine shutdown cancels the AI gesture and removes its touch proxy before restoring the native window. The official text-size formula uses the short edge in all three modes.

The offline `wave4-device-fixes` verification passed 93 translation-core and 212 extension JVM tests with zero failures, errors or skips. Both 135-row replays had zero drift. The avoidance regression held the committed layouts and stack height across 11 animation frames with zero full-player invalidations. The touch regression verified immediate proxy removal, native sibling delivery after shutdown and unchanged saved position after cancellation.

| Official MPP | Original YouTube APK | Desktop validation | Settings XML | DEX audit |
| --- | --- | --- | --- | --- |
| 2.6.0 | 21.35.448 (stable) | Pass | 3 of 3 | Pass |
| 2.6.0 | 21.49.128 (experimental) | Pass | 3 of 3 | Pass |
| 2.7.0-dev.6 | 21.35.448 (stable) | Pass | 3 of 3 | Pass |
| 2.7.0-dev.6 | 21.50.523 (experimental) | Pass | 3 of 3 | Pass |

The initial matrix is recorded in `work/wave4-device-fixes/initial/matrix-summary.json`. Initial experimental probes used `--force` because the earlier add-on metadata did not list those targets. Desktop kept `--validate` enabled.

The final `wave4-device-fixes-final` offline verification passed 93 translation-core and 213 extension JVM tests, module boundaries, packaging and credential scanning. Desktop 2.7.0 repeated all four cases with `--validate --unsigned --save-original=OFF --exclusive` and the declared target list. The independent absent, custom and existing-loopback settings fixtures also passed.

The frozen candidate is `build/verification/wave4-device-fixes-final/patches-2.0.3.mpp` (533,031 bytes), SHA-256 `543f4fe51fbc9b064d057271a1e9955f79e4bb17b025664985359ab9ad0d6e02`. The build receipt and reports are under `validation/runs/wave4-device-fixes-final/`, and the composition evidence is under `work/wave4-device-fixes/final/`.

Native Android device playback remains pending.

### Wave 5 Shorts isolation, position memory and translation source

At `2075391`, `CaptionOverlay.ensureTouchProxy` (lines 2549–2557) removed the proxy when its host was the visual host. Both could resolve to `reel_player_overlay_root` in Shorts. `CaptionOverlay.beginDrag` (line 2442) called `requestDisallowInterceptTouchEvent(true)` only after a child received DOWN, leaving the initial dispatch visible to the player. Stock YouTube 21.35.448 binds `reel_player_overlay_root` to `mfu` and uses `shorts_player_view_container` in its creation editor. Stock Shorts `ReelWatchPagerViewPager.onInterceptTouchEvent` forwards the motion event to `asng.f` at DEX code-unit offset 14 before delegating to its parent. `asng.f` feeds `GestureDetector.onTouchEvent` at offset 4. The registered listener `mer.onLongPress` writes the pager's gesture flag `i` at offset 3. Player overlay code can also invoke its native callback from `arkx.onTouchEvent`. The inspected Morphe positioning paths select native caption windows through `StableCaptionBlocks.Window`. In 2.6.0 the call is `DualCaptionOverlay.afterViewportLayout → CaptionPosition.apply`. In 2.7.0-dev.6 it is `CaptionPresentation.afterViewportLayout → positionGroup`.

Shorts now claims the full caption-hit stream at the activity window before player dispatch. The AI drag updates only its anchor. The Robolectric regression checks native dispatch and both caption rows' geometry during DOWN, MOVE, UP and AI shutdown, including shutting down with a gesture in flight. The exact native layout change in the original device report remains untraced on a device.

Watch portrait and fullscreen share a saved center fraction, and Shorts has its own. Existing separate Watch values are read with portrait precedence when both are present. Both slots reset on an actual official vertical-position change or the always-visible reset preference. The setting gives immediate feedback and preserves the selected appearance.

The free source injects the installed Morphe Google / Edge translator into the existing source and event pipeline. It sends source-owned sentences in batches of at most five, with up to 512 UTF-16 units per item, and uses a separate cache identity. The third-language completion path yields to the free primary while raw original and authored tracks remain eligible as second rows. Existing credentials or customized provider values default to the custom API, and unconfigured users with the official Captions patch default to the free source. The source picker and reset feedback are translated in all 14 locales.

The single offline `wave5-free-and-position` invocation completed 95 translation-core tests and reported one failure among 218 extension tests. The failing Shorts regression calculated the second finger-down point from the previous position. After updating the test to sample the actual caption geometry, the targeted host suite and the remaining packaging checks passed. The combined evidence covers 95 translation-core and 218 extension tests with zero unresolved failures, errors or skips. Pagination and bilingual primary-line replay each matched all 135 rows. Module boundaries, host ABI, packaging, published metadata and credential scanning passed. The original failure receipt, follow-up receipt and JUnit XML are under `validation/runs/wave5-free-and-position/`.

| Official MPP | Original YouTube APK | Desktop 2.7.0 validation and rebuild | Settings XML | DEX audit |
| --- | --- | --- | --- | --- |
| 2.6.0 | 21.35.448 | Pass | 3 of 3 | Pass |
| 2.6.0 | 21.49.128 | Pass | 3 of 3 | Pass |
| 2.7.0-dev.6 | 21.35.448 | Pass | 3 of 3 | Pass |
| 2.7.0-dev.6 | 21.50.523 | Pass | 3 of 3 | Pass |

All four cases used the same frozen bytes and ran without `--force`. The custom and existing-loopback fixtures passed. The absent fixture initially carried the resource table from the previous wave. Its isolated copy was recompiled with the default strings from the frozen bundle and passed with both stock settings pages. The four Desktop runs and their audits were retained. The composition receipt is `work/wave5-free-and-position/final/matrix-summary.json`.

The frozen candidate is `build/verification/wave5-free-and-position/patches-2.0.3.mpp` (540,640 bytes), SHA-256 `e2dcde199b9d4e18fe5f940b72569990d9af5c9612f0cdb1a5a478a9aa5e9849`. Device playback and live Google / Edge requests remain unverified.

### Wave 5.1 settings translation and third-language completion

Morphe 2.6.0 and 2.7.0-dev.6 both inflate the preference tree, translate each XML element against the Android group child at the same index, and then sort the tree. The mirrored appearance row now precedes the reset row in the DOM with orders 0 and 1. Free mode disables the custom API rows while preserving their positions and keys. The settings regression traverses the inflated tree against XML in both modes and after reopening the page.

The read-only observer matches the stable translated session through its source identity, video and document key. The dev observer matches the accepted native request and selection owner before sampling the session. Both sample the published secondary text and its time bounds, preserving the distinction between Simplified and Traditional Chinese across case variants. The add-on resolves the identity from the original English carrier for the selected rendition and uses Morphe's own language normalization for outbound batches.

For a reserved session, both translation modes give Morphe 4.75 seconds before allowing fallback. The observer stays active after the deadline and an official sample supersedes local output. The free primary and auxiliary host batches share a fair lock with waiting primary work taking precedence, and auxiliary calls respect the host's cooldown and batch limits. Unsupported or failed host batches can use the existing strict Timed Text path. A missing initial track request leaves the completion attempt available for the next playback tick.

The single offline `wave5-1-hotfix` verification ran 95 translation-core and 222 extension JVM tests with zero failures, errors or skips. Pagination and bilingual primary-line replay each matched 135 of 135 rows. All 49 Python contract tests, 14 locale catalogs, source and compiled module boundaries, bundle packaging and credential scanning passed. The summary and archived JUnit XML are under `validation/runs/wave5-1-hotfix/`.

The frozen candidate is `build/verification/wave5-1-hotfix/patches-2.0.3.mpp` (541,639 bytes), SHA-256 `fb5faeac501fa3d9c0223fd79cf2581ca04a33e9100c4b49bc2af54268414df6`.

Desktop 2.7.0 validated and rebuilt four unsigned APKs with those same frozen bytes. All cases passed without `--force`.

| Official MPP | YouTube | Settings XML | DEX audit |
| --- | --- | --- | --- |
| 2.6.0 | 21.35.448 | 3 of 3 | Pass |
| 2.6.0 | 21.49.128 | 3 of 3 | Pass |
| 2.7.0-dev.6 | 21.35.448 | 3 of 3 | Pass |
| 2.7.0-dev.6 | 21.50.523 | 3 of 3 | Pass |

The XML audit checked strict DOM order across 132 preference containers in the 12 settings variants and confirmed the mirrored appearance and reset rows at orders 0 and 1. The stable DEX audits completed separately on the original composition outputs after PowerShell interrupted the combined audit log capture. The absent, custom and existing-loopback fixtures passed. The absent fixture reused the isolated Wave 5 resource table after a byte comparison of the frozen localization inputs. The matrix and XML receipts are under `work/wave5-1-hotfix/final/`. Native device playback and live provider calls remain pending.

### Wave 6 native translation handoff, free recovery and shared bilingual source

The Cronet Timed Text hook observes the original URL before writing the request URL back to the same argument register. AI playback removes an unsigned `tlang` from requests for the foreground video. The native renderer normally treats the same track as a cache hit. A stripped request arms one owner- and selection-scoped replay when AI turns off or the player becomes compact. The replay bypasses that equality check once, with the official selection refresh available as a fallback. Morphe 2.6.0 exposes `PreferredCaptionLanguagePatch.refreshCaptionSelection()`. The 2.7.0-dev.6 route resolves `CaptionTracks.selectionForVideo(video)` before refreshing that owner.

Both official versions dispatch external translation from `CaptionSession.pump()` through `translateSlot()`. The optional hooks release the official worker while AI owns captions and also cover ownership changes between slots. The next eligible native demand can resume official translation after handoff. Direct calls through the add-on's Morphe translator adapter remain available.

Free ASR uses source pauses and shorter sentences for unpunctuated text. Batches keep usable translations as a partial plan and apply provider backoff to the missing ranges. A primary reservation spans the block's batches. The original-language second row uses the committed unit's source word boundaries to follow each page. Third-language translations use the available primary units in the playback window and cache by unit within the video, selection and target. Verified manual tracks still use their uploaded timings. The second row allows two lines and drops to one when the caption stack needs the height.

The single offline `wave6-zero-native-and-bilingual` run passed 97 translation-core tests and ran 224 extension tests. One assertion still expected the entire free batch to be discarded on cooldown. Five targeted tests passed after the assertion was corrected and the native cache replay was added. Pagination and bilingual primary-line replay each matched all 135 rows. The 49 Python contract tests, 14 locale catalogs, source and compiled boundaries, 33 host ABI methods and Manager DEX packaging passed across the original and follow-up checks. The known-value scanner read six matching environment values in its subprocess and printed none. A separate artifact and log pattern scan read no environment values and found no matches. An R8 keep-rule correction was required before freezing. Receipts and JUnit reports are under `validation/runs/wave6-zero-native-and-bilingual/`.

The frozen candidate is `build/verification/wave6-zero-native-and-bilingual/patches-2.0.3.mpp` (553,596 bytes), SHA-256 `762bbc788ddffc79174466c97861c20c3caf919a6de3ba4248fe1b0c3806bccf`.

Desktop 2.7.0 validated and rebuilt all four compositions with the same frozen MPP and without --force. Settings XML passed in all 12 variants, and the DEX audit located the Timed Text writeback, cache replay and two official session gates in all four APKs.

| Official MPP | YouTube | Desktop validation and rebuild | Settings XML | DEX audit |
| --- | --- | --- | --- | --- |
| 2.6.0 | 21.35.448 | Pass | 3 of 3 | Pass |
| 2.6.0 | 21.49.128 | Pass | 3 of 3 | Pass |
| 2.7.0-dev.6 | 21.35.448 | Pass | 3 of 3 | Pass |
| 2.7.0-dev.6 | 21.50.523 | Pass | 3 of 3 | Pass |

The absent, custom and existing-loopback fixtures passed. The matrix receipt is under `work/wave6-zero-native-and-bilingual/final/`. Native device playback and live provider calls remain unverified.

### Wave 7 miniplayer captions and official settings

The AI overlay enters `MINIPLAYER` only for stable `WATCH_WHILE_MINIMIZED` with a verified visible video surface and current player ownership. Morphe 2.6.0 permits this by default. Hosts with `morphe_captions_in_miniplayer` apply it live and default to enabled. The current process miniplayer type takes precedence over the saved type. Standalone mode and the four restrictive official types leave captions with the host.

The miniplayer uses the ordinary cue size law against the visible video and places captions automatically inside its safe area. It leaves touch handling to the player. The bilingual stack keeps its primary cue and reduces the secondary row from two lines to one before hiding it. AI ownership reuses the active translation and source timelines. Sliding, dismissal, CC changes, and PiP retract obsolete overlay work. PiP restores native drawing before allowing an owner- and selection-scoped translation replay.

Both official builds use the bilingual primary profile and its own size, width mode, width and position. The independent option controls secondary styling, size, order and spacing. Appearance edits apply to the cue on screen during pause. Width migration preserves a stored current width, otherwise converts a non-default safe width before considering the older width key. The default secondary language uses the official application locale when available.

The single offline `wave7-miniplayer-and-settings` verification passed 97 translation-core JVM tests and recorded two glyph replay failures among 231 extension tests. The cancellation moved to the display retraction path and the subsequent 93 targeted tests passed, including both failures. Pagination and bilingual primary-line replay each matched all 135 rows. All 49 Python contracts, 14 locale catalogs, module boundaries, 33 host ABI methods, and Manager DEX packaging passed across the original invocation and the follow-up checks.

The credential scanner uses static patterns for source, reports and archived artifacts. The negative fixture removes its synthetic token after asserting detection. The final scan checked 1,092 files and archive entries with zero matches. The original and follow-up receipts are under `validation/runs/wave7-miniplayer-and-settings/`.

The frozen candidate is `build/verification/wave7-miniplayer-and-settings/patches-2.0.3.mpp` (555,072 bytes), SHA-256 `c1985ab2a93e54cde147cee60134d6bb52ef387fe85ae75f68b47ce0f1a2a602`. Wave 7 verification covers the offline build and Robolectric playback.

### Wave 7.1 startup hotfix

On YouTube 21.35.448 with Morphe 2.6.0 and Android 17, the caption hook runs before the host creates the window decor. Caption setup binds the second line and runtime ports before window observation. The player and caption view lookups use the host's existing decor. Player and Shorts observers attach after window readiness, and a missing second-line preference mirror is rebound from the available application context. The official miniplayer patch is first read when a minimized player needs an eligibility decision. Later preference changes refresh that decision.

The single offline `wave7-1-oncreate-fix` run passed 97 translation-core JVM tests and 231 of 232 extension JVM tests. The lifecycle fixture failed because it assumed the official miniplayer test double was fresh for every test. The corrected fixture checks for reads and initialization during the current startup. All 66 tests in the host test class then passed in the targeted offline recheck, leaving no unresolved failures, errors or skips across the two reports. The 49 Python contract tests, 14 locales, published metadata, package boundaries, 33 host ABI methods, Manager DEX packaging and credential scan passed. The original run and follow-up receipts are under `validation/runs/wave7-1-oncreate-fix/`.

The frozen candidate is `build/verification/wave7-1-oncreate-fix/patches-2.0.3.mpp` (555,378 bytes), SHA-256 `2902eb4d19a88b7e1decfacfdd52e85e2be2bc49f9ebeb6ccbb95bdbbaab654d`. The startup hotfix was exercised in Robolectric. Device playback remains unverified.

### Wave 7.2 pre-onCreate PiP hotfix

The device trace showed the first `INTENT_APPLY` at epoch 1 and three completed translation blocks with zero `REBUILD_DISPLAY_RESULT` events. The owner hook now starts outside PiP and advances the owner epoch before playback. Later PiP queries require an active Activity with existing window decor and tolerate runtime and linkage failures. The overlay binds its Activity and caption surface during the hook, and rendering waits for decor. `HOOK_FAILURE` diagnostics contain only the callback, exception class and first frame's method name.

The `wave7-2-pip-oncreate-fix` offline full verification passed 97 translation-core and 233 extension JVM tests with zero failures, errors or skips. The startup regression verifies the owner epoch, both Activity bindings, the first video's display event and visible caption, and PiP and miniplayer transitions after window readiness. All 49 Python contracts, 14 locale catalogs, published metadata, source and compiled boundaries, Manager DEX packaging and credential scanning passed. Reports are under `validation/runs/wave7-2-pip-oncreate-fix/`.

The frozen candidate is `build/verification/wave7-2-pip-oncreate-fix/patches-2.0.3.mpp` (555,685 bytes), SHA-256 `c89dd6a383aaa07472d34c8a38bf58a0b85d70e560a999b836af36a201a8a2fd`. The lifecycle regression ran in Robolectric. Native device playback with this candidate is pending.

### Wave 8 bilingual pipeline

Source Unit windows publish independently of primary-page submission. A revision of the official carrier reuses the active engine, source snapshot and same-target translation cache when the logical primary and source rendition agree. The secondary preference immediately evaluates the current player position, including paused playback. A suppressed official worker leaves acquisition to the local Unit pipeline.

The original-language route projects the shared source Unit with its word timing. The third-language route translates the same Unit and measures the result in the secondary language. The uploaded route preserves authored cue windows. All three use the existing page planner and supply timed secondary line plans to the overlay. The primary page executor uses the bilingual measurement contract for the normal and prepared-page paths. Secondary page changes reuse the committed primary Layout and its placement.

Auxiliary loading and translation use a bounded, cancellable executor. Free-translation admission gives primary work immediate access and the auxiliary translator keeps separate provider cooldown state. The active diagnostic summary retains AUX_ROUTE, AUX_PAGE, AUX_WORK and CAPTION_SWITCH alongside the 128-entry history.

The single offline full run used the workspace verification command with run ID `wave8-bilingual-pipeline`. It passed 100 translation-core tests and 237 of 239 extension tests. The dual-row avoidance fixture now waits for the painted secondary page, and owner retirement clears auxiliary pages left outside the active load. A targeted offline follow-up passed all 108 selected tests, including both initial failures, and built the frozen candidate. The combined reports cover 100 translation-core and 239 extension tests with zero outstanding failures, errors or skips. Both 135-row replays matched their baselines. The 49 Python contracts, 14 locale catalogs, metadata, source and compiled boundaries, 33 host ABI methods and Manager DEX packaging passed. The final credential scan checked 790 files and archive entries with zero matches.

The frozen candidate is `build/verification/wave8-bilingual-pipeline/patches-2.0.3.mpp` (562,259 bytes), SHA-256 `f624b134b0465eca31616dce3133812d55fe64c8c74a023275173a7da1eebd5a`. The full and targeted receipts are under `validation/runs/wave8-bilingual-pipeline/` and its `follow-up/` subdirectory. Playback validation ran in Robolectric.

### Wave 9 stability and compliance convergence

Visit and Session activation is atomic. Watch and Shorts can re-enter the same video without a new `videoId` callback. Cache wake-ups run asynchronously. Lifecycle diagnostics use a separate buffer.

Bilingual routing uses the same language and script matching rules for `A_SOURCE`, `A_TRACK`, `C_TRACK`, `B_TRANSLATE`, `WAIT` and `UNAVAILABLE`. A two-stage commit keeps the active secondary page visible while its replacement is prepared.

Disabling translation suspends the `MorpheCaptionStyleMirror` listeners and window observation. Host hooks and reflection calls contain exceptions and rate-limit redacted diagnostics. Abandoned `FAILED` blocks cannot consume the `pageRepair` budget.

A single offline run of `verify-full.cmd` with `-RerunTests` passed 100 translation-core and 266 extension tests with zero failures, errors or skips. All 49 Python contracts, 14 locale catalogs, metadata checks, source and compiled boundaries and 33 host ABI methods passed. Manager packaging included root `classes.dex`, `extension.mpe` and four classes indexed in `META-INF/morphe/patch-classes`. The credential scan found zero matches in 784 files and archive entries. The receipt and JUnit XML are under `validation/runs/wave9-stability-convergence/`.

The frozen candidate is `build/verification/wave9-stability-convergence/patches-2.0.3.mpp` (568,517 bytes), SHA-256 `d69d990218252ccd91f81d0c6ccc9badf9af788fddd6587e16548d4b179a128b`. All four Desktop runs and three independent fixtures used these same bytes with version checks enabled.

| Official bundle | YouTube | Desktop 2.7.0 `--validate` and unsigned rebuild | Settings XML | DEX audit |
| --- | --- | --- | --- | --- |
| 2.6.0 | 21.35.448 | Pass | 3 of 3 | Pass (65,850 classes) |
| 2.6.0 | 21.49.128 | Pass | 3 of 3 | Pass (67,926 classes) |
| 2.7.0-dev.6 | 21.35.448 | Pass | 3 of 3 | Pass (66,274 classes) |
| 2.7.0-dev.6 | 21.50.523 | Pass | 3 of 3 | Pass (68,988 classes) |

All 31 `captionlocales/` entries matched the precompiled fixture inputs byte for byte. The `absent` fixture added two settings pages and left the network security attribute unset. Both `custom` and `existing-loopback` preserved `@xml/host_security` and added no fallback pages. All three passed. The reports and output APK hashes are under `work/wave9-stability-convergence/final/` in the case directories and `matrix-summary.json`. On-device playback remains pending.

## Earlier Morphe settings migration and composition

The v2.0.2 release targets Morphe Patches 2.5.0 and 2.6.0-dev.2. It builds with Gradle 9.9.3, the Morphe patches plugin 2.2.0, Patcher 2.8.2 and Android SDK 36 for the extension. SDK 36 retains the Android APIs used by the existing Robolectric tests.

Plugin 2.2.0 writes an index at `META-INF/morphe/patch-classes` and ships the patch classes as JVM bytecode and Android DEX. The supported minimums are Desktop 2.6.3 and Manager 2.10.2, the first stable versions of those tools with Patcher 2.8.2. In that Patcher release, the Desktop loader enumerates the class entries and the Manager loader enumerates the same entries and loads their DEX counterparts. The archive check verifies both forms for all four indexed classes. Manager compatibility was checked against its stable loader and the built archive.

## Publication

### v2.0.3

- [GitHub Release v2.0.3](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/tag/v2.0.3) was published by [release.yml](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/48096689946) from `69e7b4c1e525c0411736451df4522a8d8e3c546b`. The release commit and tag point to `37138a9781428151d8173548fcfedd028ce5817f`, and the workflow backmerged that commit to `dev`.
- [`patches-2.0.3.mpp`](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/download/v2.0.3/patches-2.0.3.mpp) is 485,519 bytes with SHA-256 `ad03d04fc6985ecf1e1a2cbcb987a814e77cf3dcdc23c52de28a537ce847675e`. The downloaded asset matches the release archive. `gh attestation verify` verified its provenance against `release.yml` at the source commit, and the anonymous Morphe Manager source check passed.
- [Dev validation](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/48095806119) passed. The [release verification archive](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/48096689946/artifacts/16183707591) records 93 translation-core and 167 extension JVM tests with no failures, errors, or skips. The separate [main push validation](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/48096680157) failed in `TranslationSchedulingContractTest.permanentlyBadPaidRepliesReachAnAbandonmentBudget` with an assertion caused by a `JSONException`. That test passed during release verification.

### v2.0.2

- [GitHub Release v2.0.2](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/tag/v2.0.2) uses the existing tag `v2.0.2` at `b8b91eefd2210a323f3fd853d4804d721ed46e49`.
- [`patches-2.0.2.mpp`](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/download/v2.0.2/patches-2.0.2.mpp) is 484,303 bytes with SHA-256 `61da6b5b830957a28e5dc9e6daa585d6ad684c4866aa440ab0deb0979be135ae`.
- The [recovery workflow](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/47817381668) rebuilt from the tagged commit, verified the bundle, and published the attested bytes. Its comparison to the [original CI archive](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/47813735540/artifacts/16057462365) found differences only in the build timestamps. [GitHub Build Provenance](https://github.com/YYDarlinker/morphe-ai-caption-translator/attestations/77480196) was verified for the downloaded release asset with `gh attestation verify`.
- The [original release workflow](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/47813735540) pushed the release commit and tag before the remote rejected its Git notes ref.

## Settings and playback

- The settings patch writes `morphe_addon_prefs.xml` during execution. Morphe inserts `ai_caption_settings_screen` at **Playback → Captions → AI caption translation**, immediately after `morphe_captions_presentation`, in all three icon variants. The child uses `cap_ai_title` and `cap_ai_summary` and has no icon.
- The merge replaces declarations for the AI screen key and preserves other add-ons. The stock settings fixture receives the page in both settings fragments. Existing Morphe templates, including empty templates, suppress the stock fallback.
- Morphe's search index traverses the AI screen, indexes its titled settings and records its key in the navigation path.
- A committed native source track and an auto-translated selection with an authored target track both render in the AI overlay with zero model requests. Other auto-translated selections use the preferred source and model translation. Switching between valid tracks replaces the render session atomically and revokes the previous session's output.
- The active display session masks the whole native window, including native child views and Morphe's dual-caption overlay. The mask stays in place during source loading and retries, cue gaps, page changes, the 180 ms glyph transition, and temporary watch or Shorts layout transitions.
- Turning AI or native CC off, losing the committed track, leaving the supported player surface (including PiP), yielding to NekoCap, or reaching a terminal failure restores the original window alpha and requests a redraw. A first source render fault clears the overlay and retries with the mask held. A second fault before a successful draw ends display ownership.
- For Morphe Dual, the bridge resolves the logical primary when the committed track is a source carrier. A same-track selection replay preserves the session across signature and format changes. Timed Text observation is scoped to the current visit and committed revision and must match video, track ID, language, kind, name and target. A matching native primary request with fresh signature or PO Token parameters can update or wake an unfinished source load. Format-only and secondary requests cannot replace its URL.
- The track bridge verifies that the model initializer and manual selection share the committed-track dispatcher. This supports the new initializer shape in 21.49.124. The Timed Text hook observes the same Cronet engine and URL through the official cookie wrapper. The flyout hook retains the official panel and updated insertion index.
- The independent settings dialog uses the selected locale for action direction and start/end spacing. The migration paths for 1.6.2 and 2.0.1 retain profile data and the AES-GCM Keystore alias.

## Verification on 2026-12-07

The candidate passed 93 translation-core and 159 extension JVM tests with zero failures, errors or skips. These cover the 135-row display timeline, all 16 original capture fixtures, the 1.6.2 and 2.0.1 profile and AES-GCM migration, bottom avoidance, the glyph transition, and native and official dual-caption ownership during re-enabling, page gaps and handoffs. The 49 Python contract tests, the published metadata check, the 14 locale catalogs, three settings resource fixtures and `:patches:buildAndroid` passed.

| Original YouTube APK | Official bundle | Desktop 2.6.3 `--validate` and APK rebuild | Settings XML | DEX audit |
| --- | --- | --- | --- | --- |
| 21.35.448 | 2.5.0 | Pass | 3 of 3 | Pass |
| 21.47.483 | 2.5.0 | Pass | 3 of 3 | Pass |
| 21.35.448 | 2.6.0-dev.2 | Pass | 3 of 3 | Pass |
| 21.49.124 | 2.6.0-dev.2 | Pass | 3 of 3 | Pass |

Each Desktop run selected Captions, Shorts autoplay, Mark as watched, Autoplay control and AI caption translator. The DEX audit checked the current window's draw and attach hooks, the reversible alpha mask and the official dual-caption primary-track and overlay methods. On-device playback with the new candidate remains open.

The frozen candidate is `build/verification/native-caption-ownership-a/patches-2.0.1.mpp` (484,303 bytes), SHA-256 `1fb2bf3719be7f9ebe705290b3d52a424dacde806f346de77f4514e68f101d3e`. The JVM and Python summary and the Desktop matrix receipt are under `validation/runs/native-caption-ownership-a/`. The four Desktop reports, decoded XML variants and DEX audits are under `work/upstream-2.5/native-caption-ownership-a-desktop/`.
