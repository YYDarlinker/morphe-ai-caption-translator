# AGENTS.md — Anchored AI Captions

Repository-level instructions for AI coding agents working in this checkout.

## Session Startup Checklist

1. Read [docs/ROADMAP.md](docs/ROADMAP.md) for the active `v2.2.0` milestone plan and current task status.
2. Read [docs/PROJECT-STATE.md](docs/PROJECT-STATE.md) and [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) for the published baseline and verified target matrix.
3. Run `git status` and check the active branch before editing. Keep `main` clean and isolate development on dedicated feature branches.
4. **Large device logs:** Never read large on-device diagnostic or debug log files unless the user explicitly instructs you to. Leave heavy device log forensics to dedicated external sessions when requested.
5. Verify repository code, bytecode signatures, and upstream behavior directly before concluding. Never guess.

## Product Scope & Frozen Architectural Boundaries

- **Anchored AI Captions** is an independent Morphe add-on that translates YouTube subtitles in real time using a user-supplied OpenAI-compatible API, focusing on context-aware semantic re-segmentation and timeline anchoring.
- **Permanent architecture:** Independent `translation-core` timeline + thin read-only host adapter + official style mirroring + independent lightweight overlay. Do **not** integrate into native YouTube/Morphe rendering pipelines (Options C / C' are permanently No-Go), and do **not** revive a free primary translation mode.
- **100% self-maintained:** Design all compatibility, host capability contracts, and degradation paths assuming upstream Morphe will never add custom `AddOnApi` hooks for this add-on. Do not depend on upstream PRs.
- **Hard prohibitions (never re-introduce):**
  - Do not mutate official `CaptionSession.pump().running`.
  - Do not throw preemptive `IOException` before Cronet.
  - Do not reflect on official private internals (`CaptionBlockTranslator`, `CaptionSession`, `StableCaptionBlocks`, etc.).
  - Do not duplicate Morphe's channel-memory database or persistence; read or observe only the thinnest effective active state boundary.
  - Never relax core uniqueness checks or fingerprints merely to broaden declared YouTube version support.
  - Keep a single public patch entry (`AI caption translator`); keep network security policy owned by the host and other patches.

## Frozen `v2.1.1` Runtime Contracts (Do Not Regress)

1. **Ownership & takeover:** `onDrawn()` takeover authorization is bound to `visit + generation + surface`; takeover failure triggers immediate `hideView()`; `sourceOnly` carries valid display intervals; `shortsExitBlocked()` is isolated by `shortsVisit` and `state != MINIPLAYER`; never display AI output prematurely on `UNKNOWN`.
2. **Watch placement:** Ordinary Watch auto-placement uses deterministic bottom-anchor projection (15% safe zone + 95% bottom anchor) and the sole `CaptionBottomObstacles` avoidance engine (no per-frame native Y sampling, no runtime calibration).
3. **Atomic swaps & cleanup:** Commit cue swaps atomically per tick via `TranslationOutput.Frame` with `refreshSurface(true)` anti-race protection. Inter-cue gaps call `hideContent()` (preserving avoidance state); exit, video switch, or host change calls `hideView()` for hard cleanup.
4. **Direct-track bilingual line:** `sourceOnly=true` bilingual second line works end-to-end (`A_TRACK`, `C_TRACK`, and shared `DirectCaptionWindows` `ONLINE` fallback), routed by the actual primary language, using zero paid LLM calls and cookie-free OkHttp (`GTX -> Edge`), failing silently without blocking the primary line.
5. **Upgrades & diagnostics:** Upgrades from `v2.0.3` or earlier default AI off so users explicitly re-enable API usage. Preserve the bounded `DISPLAY` (64) and `LAYOUT` (384) diagnostic rings.

## Core Engineering Principles (`v2.2.0+`)

1. **Degradable convenience, strict safety:** Optional convenience features (such as Flyout menu shortcuts) may degrade conditionally under explicit per-composition policy; core safety invariants (track identity, lifecycle, stale-output isolation, native recovery) never degrade.
2. **Layered decision model:** Keep four layers strictly separated:
   `user preferences -> effective host state -> add-on privacy/cost policy -> final caption source decision`.
3. **Verifiable compatibility:** Treat upstream compatibility as a verifiable engineering artifact across structure, invocation, and behavior. Keep structural compatibility matrices (Desktop rebuild, resources, DEX/reflection audit) separate from on-device behavioral matrices.
4. **Transparency over opacity:** Keep complexity internal while giving users clear visibility and control over caption sources, external data transfers, and API usage. Do not add fabricated price/cost estimators.

## Verification, Upstream Tracking & Release Discipline

- **Three-Check Protocol** on every Morphe or YouTube update:
  1. Official DEX interfaces and dynamic reflection targets.
  2. Official preference key semantics (including per-channel state).
  3. Real-device rendering and playback behavior.
- **Local Windows commands:**
  - Daily checks: `.\tools\workspace\dev.cmd --offline`
  - Android patch bundle: `.\tools\workspace\dev.cmd :patches:buildAndroid --offline` (run after JVM/resource tasks because JVM packaging can replace the patch JAR)
  - Full candidate verification: `.\tools\workspace\verify-full.cmd -RunId <id> -Offline -RerunTests`
  - Composition checks: Desktop CLI `patch --validate --unsigned --save-original=OFF --exclusive`, `:patches:verifyCaptionSettingsResources`, and `:patches:auditComposition` (see [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md)).
- **Branching & release flow:**
  - Work on dedicated feature branches -> squash into a single clean conventional commit (`fix:` / `feat:`) on `dev` (preserving the original feature branch) -> regular merge commit from `dev` to `main` -> manually run `release.yml` on `main` with `expected_version`.
  - Release notes, `CHANGELOG.md`, and `patches-bundle.json` must use plain, user-facing English explaining changes relative to the previous release without internal jargon.
- **Keeping docs current:** Update milestone checkboxes in [docs/ROADMAP.md](docs/ROADMAP.md) as work completes, and keep [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) and [docs/PROJECT-STATE.md](docs/PROJECT-STATE.md) aligned with verified evidence.
