"""Lightweight repository hygiene checks (stdlib only)."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LARGE_FILE_LIMIT = 1024 * 1024  # 1 MiB
LARGE_FILE_ALLOWLIST = {"gradle/wrapper/gradle-wrapper.jar"}
BINARY_EXTENSIONS = {".jar", ".mpp", ".mpe", ".apk", ".zip", ".gz", ".png", ".jpg", ".jpeg", ".webp", ".ico", ".keystore", ".jks"}
GENERATED_FILES = {"patches-list.json", "patches-bundle.json", "package-lock.json"}
EOL_EXEMPT_PREFIXES = (
    "translation-core/src/test/resources/",
    "extensions/extension/src/test/resources/",
    "patches/src/main/resources/captionlocales/",
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def git_paths(*args: str) -> list[str]:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    return [entry.decode("utf-8") for entry in result.stdout.split(b"\0") if entry]


def markdown_targets() -> list[Path]:
    paths: list[Path] = []
    for name in ("README.md", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md", "translation-core/src/test/resources/README.md"):
        p = ROOT / name
        if p.is_file():
            paths.append(p)
    for pattern in ("docs/*.md", "docs/history/*.md"):
        paths.extend(sorted(ROOT.glob(pattern)))
    return paths


def main() -> int:
    errors: list[str] = []

    # 1. Tracked files must never match .gitignore rules.
    for ignored in git_paths("ls-files", "-ci", "--exclude-standard", "-z"):
        errors.append(f"tracked file matches .gitignore: {ignored}")

    tracked = git_paths("ls-files", "-z")

    # 2. Prevent accidental large binary/log commits.
    for rel in tracked:
        if rel in LARGE_FILE_ALLOWLIST:
            continue
        p = ROOT / rel
        if p.is_file() and p.stat().st_size > LARGE_FILE_LIMIT:
            errors.append(f"tracked file exceeds 1 MiB limit ({p.stat().st_size} bytes): {rel}")

    # 3. Verify local relative Markdown links resolve.
    for md in markdown_targets():
        text = md.read_text(encoding="utf-8", errors="replace")
        # Skip fenced code blocks.
        in_fence = False
        for lineno, line in enumerate(text.splitlines(), 1):
            stripped = line.lstrip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for match in LINK_RE.finditer(line):
                raw = match.group(1).strip().strip("<>")
                if not raw or raw.startswith(("#", "http://", "https://", "mailto:", "file://")):
                    continue
                target = raw.split("#", 1)[0].split("?", 1)[0]
                if not target:
                    continue
                resolved = (md.parent / target).resolve()
                if not resolved.exists():
                    errors.append(f"broken relative link in {md.relative_to(ROOT).as_posix()}:{lineno} -> {raw}")

    # 4. Prevent mixed CRLF/LF line endings inside source/doc/workflow files.
    for rel in tracked:
        if rel in GENERATED_FILES or rel.startswith(EOL_EXEMPT_PREFIXES):
            continue
        p = ROOT / rel
        if not p.is_file() or p.suffix.lower() in BINARY_EXTENSIONS:
            continue
        data = p.read_bytes()
        if b"\x00" in data:
            continue
        has_crlf = b"\r\n" in data
        has_lf = b"\n" in data.replace(b"\r\n", b"")
        if has_crlf and has_lf:
            errors.append(f"mixed CRLF and LF line endings: {rel}")

    if errors:
        for err in errors:
            print(f"HYGIENE ERROR: {err}", file=sys.stderr)
        print(f"Repository hygiene check failed with {len(errors)} issue(s).", file=sys.stderr)
        return 1

    print(f"Repository hygiene OK: {len(tracked)} tracked files, {len(markdown_targets())} Markdown docs checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
