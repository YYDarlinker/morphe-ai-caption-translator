## Summary

Describe what changed and why.

## Verification

- [ ] Ran daily checks (`.\tools\workspace\dev.cmd --offline` or `python3 tools/verify_current.py`)
- [ ] Ran repository hygiene checks (`python3 tools/check_repo_hygiene.py`)
- [ ] Updated or added tests covering the changed behavior

## Compatibility & Composition

- [ ] Confirmed official Morphe Patches / YouTube target impact (or noted `N/A`)
- [ ] If patch bytecode, settings XML, or dependencies changed: ran `:patches:buildAndroid`, Desktop `--validate` composition, and `:patches:auditComposition`

## Privacy, Costs & Docs

- [ ] Verified no credentials, keystores, APKs, or unredacted diagnostics are included
- [ ] Disclosed any changes to external network requests, paid API fallback, or billing behavior
- [ ] Updated `README.md` and `docs/README.zh-CN.md` if user-facing behavior changed
