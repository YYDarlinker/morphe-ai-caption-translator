# Project state

## Current published baseline: v2.1.1

- **Release:** [GitHub Release v2.1.1](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/tag/v2.1.1) (source merge `f6e1332`, release tag commit `f3a196cd0d3070829a87253fadf3396b7444ebfe`).
- **Asset:** `patches-2.1.1.mpp` (722,215 bytes, SHA-256 `afe405e93d49f8074f9741ed25ec5a86787003c7801ae717b559367772dd3264`; 76/77 archive entries byte-identical to frozen RC3 `st211rc3`).
- **Supported matrix:** Morphe Patches `2.7.0` / `2.8.0`, Manager `2.11.0+` / Desktop `2.7.0+`, Patcher `2.9.0`, Android API 29+. See [COMPATIBILITY.md](COMPATIBILITY.md) for the exact YouTube target matrix and on-device verification status.
- **Active roadmap:** [ROADMAP.md](ROADMAP.md) tracks the upcoming `v2.2.0` milestones.
- **Historical records:** Prior Wave notes, release candidates, and earlier composition matrices are archived in [history/v2.1-development.md](history/v2.1-development.md).

### Known note on v2.1.1 provenance

The remote `release.yml` run for `v2.1.1` hit a transient 50-second `raw.githubusercontent.com` CDN propagation delay during `Verify anonymous Manager source chain`, which skipped the subsequent `Attest` step (no SLSA build provenance attestation exists for `v2.1.1`). A local re-run of `verify_remote_source.py main 2.1.1` passed once the CDN refreshed. The workflow has since been updated to run `Attest` before CDN propagation verification.

## Publication

### v2.1.1

- [GitHub Release v2.1.1](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/tag/v2.1.1) was published by [release.yml](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/51810622635) from `f6e1332` (squashed from `fix/v2.1.1-stability` `5120445` into `dev` as `55ea3a9`, with `expected_version=2.1.1`). The release commit and tag point to `f3a196cd0d3070829a87253fadf3396b7444ebfe`, and the workflow backmerged that commit to `dev`.
- [`patches-2.1.1.mpp`](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/download/v2.1.1/patches-2.1.1.mpp) is 722,215 bytes with SHA-256 `afe405e93d49f8074f9741ed25ec5a86787003c7801ae717b559367772dd3264`. Archive comparison against the frozen RC3 (`build/verification/st211rc3/patches-2.1.1.mpp`, 722,214 bytes, SHA-256 `18b5e0d8d384bb5286644e3aa4693e49b2a2c7c22295a51d1a389823da1110cb`) confirmed 76 of 77 entries match byte-for-byte (including `classes.dex` and `extensions/extension.mpe`), differing only in `META-INF/MANIFEST.MF` build timestamp.
- [Dev validation](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/51810090259) passed (3m46s). The remote `release.yml` run completed publishing and final bundle verification, then timed out on `Verify anonymous Manager source chain` due to a 50-second `raw.githubusercontent.com` CDN propagation delay, which skipped the `Attest` step (no SLSA provenance attestation was emitted for `v2.1.1`). A subsequent local run of `verify_remote_source.py main 2.1.1` passed once the CDN refreshed.
- Pre-release offline verification (`st211rc3`) passed 109 translation-core and 279 extension JVM tests (388/388, zero skipped), 14 locales × 132 keys, 50/50 contract checks, credential scan (784 entries, zero matches), and the Morphe 2.7.0 / 2.8.0 Desktop composition matrix (21.35.448 / 21.49.128 / 21.50.524 on both 2.7.0 and 2.8.0; 21.47.485 on 2.7.0 only, cleanly rejected on 2.8.0). Device acceptance passed on YouTube 21.35.448 with Morphe Patches 2.8.0.

### v2.1.0

- [GitHub Release v2.1.0](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/tag/v2.1.0) was published by [release.yml](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/51067210656) from `fa5037cfb4c64180af3006aaf2009479b9642318` (with `expected_version=2.1.0`). The release commit and tag point to `874f54c3eb26a1f0c928ce2519b6e44616fd37eb`, and the workflow backmerged that commit to `dev`.
- [`patches-2.1.0.mpp`](https://github.com/YYDarlinker/morphe-ai-caption-translator/releases/download/v2.1.0/patches-2.1.0.mpp) is 718,525 bytes with SHA-256 `3128eebeec7ede16117ea5edb79ead216d1da1bb227ca3043c98b455481993ba`. Archive comparison against the frozen M3.1 RC (`build/verification/m31-rc/patches-2.1.0.mpp`) confirmed 76 of 77 entries match byte-for-byte (including `classes.dex` and `extension.mpe`), differing only in `META-INF/MANIFEST.MF` build timestamp. `gh attestation verify` passed, and the anonymous Morphe Manager source check passed.
- [Dev validation](https://github.com/YYDarlinker/morphe-ai-caption-translator/actions/runs/51066078898) passed after stabilizing a Linux runner timing race in `TranslationReplyContractTest` (`292d4e2`).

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
