# Roadmap — Anchored AI Captions

## Baseline & Target Release

- **Published baseline:** `v2.1.1` (`f3a196c`), verified against **Morphe Patches 2.7.0 / 2.8.0**, **Manager 2.11.0+ / Desktop 2.7.0+**, **Patcher 2.9.0**, and **Android API 29+**. See [COMPATIBILITY.md](COMPATIBILITY.md) and [PROJECT-STATE.md](PROJECT-STATE.md).
- **Active target release:** **`v2.2.0`**
- **Maintenance model:** 100% self-maintained. All compatibility, capability contracts, and degradation paths assume upstream Morphe will not add custom `AddOnApi` hooks for this add-on.
- **Execution discipline:** Advance sequentially from **M1 -> M6** on dedicated feature branches. Keep **M1** self-contained and release-ready so it can ship early as `v2.1.2` if Morphe Patches `2.9.0` stable arrives before `v2.2.0` is complete; otherwise continue through M6 for `v2.2.0`.
- **Repository baseline note:** Standalone repository checkout with a clean `main` branch. The four initial `Morphe Patches 2.9.0-dev.9` / YouTube `21.40.166` adaptation files are preserved on branch `wip/morphe-2.9-2140166`.

Status legend: `[ ]` pending · `[/]` in progress · `[x]` complete

Pre-`v2.2.0` repository & workspace hygiene completed: standalone repo migration, `.verification/` mirror removal, `SECURITY.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `CHANGELOG.md` formatting cleanup, `docs/RELEASING.md` generalization, `docs/PROJECT-STATE.md` split into `docs/history/v2.1-development.md`, `translation-core/src/test/resources/README.md`, `tools/check_repo_hygiene.py`, `tools/workspace/{audit,clean}-workspace.ps1`, and `.editorconfig`/EOL standardization.

---

## M1 — Release Trust Chain & Morphe `2.9.0` Compatibility Foundation

**Goal:** Fix the release provenance failure observed in `v2.1.1`, cleanly adapt Morphe Patches `2.9.0` / YouTube `21.40.166`, and establish documentation and localization guardrails.

- [x] Move the 4 uncommitted `2.9.0-dev.9` / YouTube `21.40.166` adaptation files off `main` onto a dedicated branch (`wip/morphe-2.9-2140166`), keeping `main` clean.
- [x] Fix `.github/workflows/release.yml` so `Attest` (SLSA build provenance) runs independently of `raw.githubusercontent.com` CDN propagation timeouts; expand retry coverage and error classification in `.github/scripts/verify_remote_source.py`, harmonize pinned action references on privileged release steps, and add release contract tests.
- [ ] Decouple `ShortsPlayerState` lifecycle hooks from `CaptionQuickTogglePatch.kt` into a mandatory fail-fast core hook so menu UI changes cannot take down Shorts lifecycle tracking.
- [ ] Replace implicit parameter-index assumptions for `FlyoutUtils.addFlyoutMenuItem` with explicit 7-, 9-, and 10-parameter semantic descriptors in both `CaptionQuickTogglePatch.kt` and `CompositionDexAudit.kt`.
- [ ] Inspect upstream `2.9.0` `CaptionChannelMemory` (`morphe_caption_channel_memory` / `morphe_bilingual_caption_channel_memory`) and implement thin read-only alignment with the effective active bilingual state (handling cross-channel switches, delayed channel identity, Shorts transitions, and cancelling in-flight online second-line tasks when disabled). Never duplicate Morphe's channel-memory database or persistence.
- [ ] Add guardrails in `tools/check_localization.py` to fail on unmapped or ambiguous source strings in `CaptionSettingsPatch.kt` / `source-keys.tsv`.
- [x] Reorganize `docs/PROJECT-STATE.md` (place the current published baseline at the top and archive historical Wave logs under `docs/history/v2.1-development.md`) and keep `docs/COMPATIBILITY.md` focused purely on compatibility matrices (removing `Follow-up priorities` when merging `wip/morphe-2.9-2140166`).
- [ ] Run full regression and new composition validation across Morphe `2.7.0`, `2.8.0`, and `2.9.0` (including YouTube `21.35.448`, `21.40.166`, and `21.51.370` as applicable), Manager `2.14.0`, and real-device playback. Update README generation and missing-`AddOnApi` guidance for new target boundaries.

**Exit criteria:** Existing stable targets have zero regressions; `ShortsPlayerState` is decoupled from menu probing; per-channel bilingual suppression prevents unauthorized online second-line calls; SLSA attestation is no longer blocked by CDN propagation delay.

---

## M2 — Machine-Readable Host Capability Contract & Controlled Flyout Degradation

**Goal:** Turn upstream compatibility into a verifiable, self-maintained engineering artifact covering static structure, bytecode invocation, dynamic reflection, and behavior.

- [ ] Define a machine-readable host capability manifest with dependency tiers (`required`, `conditional`, `optional`), covering structural, invocation, and behavioral contract layers.
- [ ] Include dynamic reflection targets (`CaptionPlayer`, `MorpheCaptionStyleMirror`, `CaptionSecondLine`, `CaptionTextResolver`, `AiCaptionConfig`) that `tools/verify_integration.py` does not currently cover.
- [ ] Add a local one-command upstream `.mpp` capability diff utility that inspects a newly released official bundle and reports changed signatures, preference keys, and reflection targets proactively.
- [ ] Implement five-layer controlled Flyout degradation:
  1. Strict probe-before-mutate separation (no broad `try/catch` around partial bytecode edits).
  2. Explicit capability states (`AVAILABLE`, `UNSUPPORTED`, `DISABLED_BY_POLICY`, `BROKEN`), where `BROKEN` always fails.
  3. Per-composition expected capability declarations (no global `allowMissingFlyout` flag).
  4. Reverse DEX audit confirming zero leftover callbacks, bridges, or access-flag mutations when degraded, while `ShortsPlayerState` remains intact.
  5. User-visible status in settings, diagnostics, and compatibility documentation. Keep declared stable compositions fail-fast by default.
- [ ] Split compatibility documentation into explicit **Structural Compatibility** (Desktop validation, rebuild, resources, DEX/reflection audit) and **Behavioral Compatibility** (Manager installation and on-device playback) matrices.

**Exit criteria:** Running the capability diff tool against a new official `.mpp` enumerates every impacted hook, reflection target, and preference key; Flyout degradation cannot happen silently on declared stable targets.

---

## M3 — Localization SSOT, Source Transparency, User Policies & Reproducible Builds

**Goal:** Eliminate fragile string-key lookups, give users clear visibility and control over external calls and fallbacks, and make build artifacts bit-for-bit reproducible.

- [ ] Migrate `CaptionSettingsPatch.kt` from Chinese-text lookup (`source-keys.tsv`) to stable semantic resource keys across all 14 locales while preserving existing preference keys and saved user settings.
- [ ] Isolate `RawCaptionSource` fallback cache entries by source provenance (before source transparency UI so cached fallback entries never misreport provenance).
- [ ] Preserve explicit decision reasons in `CaptionSession` (separating "no authored target track" from "authored target track load failed") and enforce external second-line policy cleanly at `CaptionSecondaryRouter` / `CaptionSecondLine`.
- [ ] Add a compact secondary settings screen (**Translation sources & fallback**) with two independent policies:
  1. Allow or forbid falling back to the configured API when an existing target subtitle track fails to load (restoring safe native display when forbidden, with no stuck wait loops).
  2. Allow or forbid external online second-line translation (explicitly naming Google / Microsoft, configurable even when bilingual display is off, cancelling in-flight online requests when turned off).
- [ ] Add a low-noise, redacted-by-default session/diagnostics summary in settings showing active primary source, secondary source, API profile name, request counts, cache hits, and latest failure category (no caption text, URLs, secrets, or fabricated price estimators).
- [ ] Eliminate the `META-INF/MANIFEST.MF` timestamp delta and verify bit-for-bit reproducible `.mpp` and `.mpe` outputs across independent clean builds.

**Exit criteria:** Changing localized copy cannot silently break resource mappings; users can independently govern paid fallback and third-party online translation; independent clean builds produce identical archive hashes.

---

## M4 — Core Reliability Debt & Progressive Modularization

**Goal:** Resolve accumulated runtime reliability debt, strengthen concurrency invariant testing, and decompose hotspot classes incrementally without rewrites.

- [ ] Add a clear-cache concurrency barrier so in-flight reads/writes cannot repopulate cleared state.
- [ ] Audit and fix stale surface and gesture edge cases across player transitions and shutdown.
- [ ] Add randomized / permuted event-order tests asserting caption ownership invariants across video switches, same-video re-entry, track revisions, delayed API responses, player mode changes, community caption handoff, and Shorts exit.
- [ ] Perform disciplined, behavior-preserving modular extraction (one orthogonal responsibility at a time; never rewrite Controller, Overlay, and Native Bridge simultaneously):
  - Extract viewport geometry/placement/obstacle avoidance and host/drag boundaries from `CaptionOverlay.java`.
  - Extract work admission, retry/backoff, and scheduling/cache coordination policies from `RebuildController.java`.

**Exit criteria:** All ownership invariants hold under permuted event sequences; extracted collaborators are independently unit-tested with zero behavioral regressions on existing replay and host suites.

---

## M5 — Performance, Resource Governance & Binary/R8 Optimization

**Goal:** Measure real runtime and binary baselines first, then tighten resource bounds, streaming efficiency, and R8 configuration safely.

- [ ] Establish reproducible baselines before modifying scheduling:
  - First-readable-caption latency and seek recovery latency.
  - 80 ms main-thread tick cost, allocation rate, and hidden-player wakeups.
  - 1–3 hour video memory and cache plateau.
  - Rapid-Shorts queue high-water marks and cancellation-to-cleanup latency.
  - `.mpp`, `.mpe`, and DEX size attribution by package and dependency.
- [ ] Tighten bounded executors and write-queue budgets based on measured stress tests, guaranteeing connection disconnects and essential resource cleanup are never dropped under backpressure.
- [ ] Add incremental streaming scan improvements and extreme-input stress tests (very long videos, dense ASR, oversized single cues, malformed timestamps).
- [ ] Adjust polling intervals only where justified by measured baselines, without regressing pause, seek, or resume responsiveness.
- [ ] Incrementally tighten `extensions/proguard-rules.pro` (`-keepclassmembernames`, `-dontoptimize`, and `PublicSuffixDatabase` relocation/trimming feasibility) with full before/after DEX audits and on-device verification.

**Exit criteria:** Stress tests confirm bounded memory and queue behavior with no dropped cleanup; any polling or R8 change is backed by measured before/after data and clean DEX audits.

---

## M6 — Provider Robustness, Translation Quality Benchmark & `v2.2.0` Release Gate

**Goal:** Harden real-world LLM provider compatibility, establish measurable translation quality/timing benchmarks, improve workspace portability, and ship `v2.2.0`.

- [ ] Expand abnormal-provider protocol replay tests (`reasoning_content` / `<think>` / `<thought>` across split SSE chunks, unclosed tags, reasoning-only replies, unsupported parameter negotiation, truncated streams, HTTP-200 error payloads), guaranteeing reasoning content never enters display or cache.
- [ ] Build a repeatable offline + opt-in live translation quality, timing, and efficiency benchmark (ASR punctuation loss, pronoun/context continuity, proper-noun consistency, numbers and negation, fast dialogue, CJK/Latin density, bilingual sync, requests-per-minute) to guide segmentation, terminology consistency, and seek/playback-speed latency improvements.
- [ ] Reduce hardcoded Windows E-drive workspace coupling in `tools/workspace/` where practical while preserving existing defaults.
- [ ] Execute the full `v2.2.0` release gate:
  - Clean offline `verify-full` run and bit-for-bit reproducibility check.
  - Full Desktop composition, settings XML, reflection, and DEX audit matrix.
  - Manager installation and on-device acceptance across Watch, fullscreen, Shorts, miniplayer, bilingual, per-channel memory, and fallback policies.
  - Plain user-facing English release notes, `CHANGELOG.md`, `patches-bundle.json`, `docs/COMPATIBILITY.md`, and `docs/PROJECT-STATE.md`.
  - Squash feature branch into `dev` -> merge `dev` into `main` -> run `release.yml` with `expected_version=2.2.0`, confirming SLSA provenance and anonymous Manager source chain.

---

## Explicit Non-Goals (Do Not Do)

- Do **not** revive a free primary translation mode.
- Do **not** integrate into native rendering pipelines or restore `CaptionSession.pump().running` / preemptive Cronet `IOException` interventions.
- Do **not** depend on upstream Morphe PRs or wait on custom `AddOnApi` hooks.
- Do **not** claim blanket or unverified support for all YouTube versions.
- Do **not** relax core fingerprints or uniqueness checks to force patches to apply.
- Do **not** add vendor-specific LLM SDKs or bloat dependencies unnecessarily.
- Do **not** add audio transcription (ASR) to the core scope.
- Do **not** enable default remote telemetry, accounts, cloud sync, or paid backend services.
- Do **not** add fabricated token-price or billing estimators.
