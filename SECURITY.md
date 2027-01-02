# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `2.1.x` | Yes |
| `< 2.1` | No |

Security fixes are released on the latest supported minor line. Older releases do not receive backports.

## Reporting a Vulnerability

Please report security vulnerabilities **privately** using GitHub Security Advisories / Private Vulnerability Reporting on [`YYDarlinker/morphe-ai-caption-translator`](https://github.com/YYDarlinker/morphe-ai-caption-translator/security/advisories).

Do **not** open a public GitHub issue or pull request for suspected security flaws, credential exposure, or exploitable runtime issues. Include:

- The affected add-on version, official Morphe Patches version, YouTube version, and Android version.
- Minimal reproduction steps or impact summary.
- Any proposed fix or mitigation if known.

This project is maintained independently on a best-effort basis; expect an initial acknowledgement as soon as practical.

## Sensitive Data Rules

Never attach any of the following to public issues, pull requests, or discussions:

- API keys, bearer tokens, cookies, or endpoint URLs containing query secrets.
- Android signing keystores (`.keystore`, `.jks`, `.pk8`) or passwords.
- Patched or unpatched YouTube APKs.
- Unredacted diagnostic exports, subtitle transcripts, or raw provider responses containing private information.

## Security Scope

In scope for Anchored AI Captions:

- Local API key encryption via Android Keystore and profile isolation.
- Credential redaction in diagnostic exports and error handling.
- External subtitle transmission boundaries (user-configured OpenAI-compatible API and optional cookie-free Google/Microsoft bilingual fallback).
- Bytecode injection safety and host network security policy ownership (this add-on does not override host network security configs).

Issues in YouTube itself, official Morphe bundles, or third-party API providers should be reported to their respective maintainers.
