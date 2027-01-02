# Release process

The [validation workflow](../.github/workflows/validate.yml) checks changes before release. The [PR helper](../.github/workflows/open_pull_request.yml) runs manually on `dev` and opens a PR to `main`. For an authorized release, manually run [Release](../.github/workflows/release.yml) on `main` after the changes land.

1. Complete [local verification](DEVELOPMENT.md) and the intended [compatibility checks](COMPATIBILITY.md). Review the exact source, public documentation and version decision.
2. Use the rules in [`.releaserc`](../.releaserc). Check breaking commits with the locked analyzer and a `BREAKING CHANGE:` footer. Custom type rules can take precedence over the default breaking-change rule.
3. The release workflow uses semantic-release to set the release identity, regenerate metadata, verify the package and publish the MPP. The MPE is embedded. Keep the changelog, manifests and generated README patch table under the release workflow's control.
4. Build provenance attestation (`Attest`) runs immediately after final bundle verification, before anonymous CDN propagation checks, so temporary `raw.githubusercontent.com` delays never skip SLSA provenance.
5. Verify the published tag, asset hash, provenance and anonymous Manager source metadata. Keep past release assets and signing material available for rollback.

Candidate verification checks published metadata while building a local package. Release verification requires matching generated metadata and an exact release identity.

## Stable release gate

For device testing, run `tools/workspace/verify-full.ps1 -Offline -RerunTests -RcVersion <version> -RunId <run-id>` from the workspace. This candidate-only option passes the version and release build ID to Gradle and checks the receipt and bundle. Published metadata stays unchanged. Record the frozen hash and run the Desktop matrix separately.

After device acceptance, squash the feature branch into `dev` with a single conventional commit (`fix:` or `feat:`) describing the shipped changes. `main` and `dev` are long-lived protected branches; preserve squashed original feature branches locally for traceability and regression checks, while temporary remote feature branches may be auto-deleted on merge (`delete_branch_on_merge = true`). Merge `dev` into `main` with a regular merge commit. Check the resulting commit range against the last release tag.

Run **Release** on `main` with the required `expected_version` input (for example `2.2.0`, without a leading `v`). Both preview and publication run the same `verifyRelease` check before `prepare`. A missing, malformed or different version blocks publication. If no release is calculated, semantic-release skips publication.

## Pre-release source validation gate

Before setting up toolchains or running `semantic-release`, `Release` runs `Verify successful source validation` using `.github/scripts/verify_source_validation.py` (with `actions: read`). The **latest** matching `validate.yml` run for the exact `main` HEAD SHA (`head_branch == "main"`, event `push` or `workflow_dispatch`) must be `completed` with `conclusion == "success"`. An older green run cannot mask a newer failure, cancellation, or in-progress run.

If this check fails because `main` HEAD is a `[skip ci]` commit or the latest validation run failed or was cancelled, trigger **Validate caption changes** manually on `main` via `workflow_dispatch`, wait for it to succeed, and then re-run **Release**.

## Post-release CDN recovery

If `Verify anonymous Manager source chain` fails solely because of transient CDN propagation delay after the release and attestation have already succeeded, **do not re-run semantic-release or re-publish the same version**. Wait for CDN refresh and re-run:

```bash
python3 .github/scripts/verify_remote_source.py main <version>
```
