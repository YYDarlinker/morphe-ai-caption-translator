# Test Fixtures (`translation-core/src/test/resources`)

This directory stores static regression fixtures consumed by JVM unit and replay tests in `translation-core` and `extensions/extension`. Do not delete fixtures without updating or retiring the referencing tests.

## Fixture Inventory

| Path | Referenced by | Purpose |
| --- | --- | --- |
| `golden/mH5TlcMo_m4.en.json3.gz`, `golden/mH5TlcMo_m4.en.vtt.gz` | `SourceTrackReplayTest` | Golden JSON3 and WebVTT source tracks used to verify equivalent source planning. |
| `r2/mH5TlcMo_m4.en.srt` | `ProviderCaptureReplayTest` | Baseline SRT source track paired with captured provider reply replays. |
| `r3/plN7JMbadRg.en.json3.gz`, `r3/plN7JMbadRg.zh-Hans.json3.gz` | `SourceTrackReplayTest` | Original non-overlapping track replay fixtures (English and Simplified Chinese). |
| `r151/plN7JMbadRg.en.json3.gz`, `r151/plN7JMbadRg.zh-Hans.json3.gz` | `SourceTrackReplayTest` | Distinct blob snapshots for the same video verifying duplicate-cue handling (`expectDup=true`). Do not deduplicate against `r3/`. |
| `r26/captured-events.json` | `ProviderCaptureReplayTest` | 31 captured provider responses covering source-coverage and dependent-end validation edge cases. |
| `r27/captured-events.json` | `ProviderCaptureReplayTest` | 27 captured provider responses covering reply acceptance and partial recovery. |
| `r28/captured-events.json` | `ProviderCaptureReplayTest`, `SourceTrackReplayTest` | 36 captured provider responses used for full-track replay and source-track alignment checks. |
| `r211/deepseek-rebound.json`, `r211/qwen-risk.json` | `ProviderCaptureReplayTest` | Provider response fixtures covering rebound/formatting edge cases and risk-handling behavior. |
| `display/deepseek-flash.jsonl`, `display/qwen3.8-flash.jsonl` | `ProviderCaptureReplayTest` | Streamed/chunked display replay fixtures for fast-model output parsing and timeline alignment. |
| `wave4a/display-timeline.tsv`, `wave4a/source-plan.tsv` | `ProviderCaptureReplayTest`, `SourceTrackReplayTest`, `BilingualCaptionPresentationTest` | Expected 135-row display timeline and source-plan baselines. |

## Adding or Updating Fixtures

- Review new captures before committing: strip API keys, authorization headers, cookies, private URLs, and personal identifiers.
- Prefer minimal, targeted fixtures over large full-session dumps.
- Update this index whenever fixture directories are added, renamed, or retired.
- Keep `r3/` and `r151/` separate—their compressed blobs and assertions intentionally cover different track behaviors.
