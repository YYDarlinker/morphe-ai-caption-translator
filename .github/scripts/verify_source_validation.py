"""Verify that the latest validate.yml run for main HEAD completed with success."""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_ALLOWED_EVENTS = ("push", "workflow_dispatch")
MAX_PAGES = 10


def _run_sort_key(run: dict) -> tuple[int, int, str, int]:
    return (
        int(run.get("run_number") or 0),
        int(run.get("run_attempt") or 0),
        str(run.get("created_at") or ""),
        int(run.get("id") or 0),
    )


def evaluate_runs(
    runs: object,
    *,
    expected_sha: str,
    expected_branch: str = "main",
    allowed_events: tuple[str, ...] = DEFAULT_ALLOWED_EVENTS,
) -> tuple[bool, str]:
    """Return (ok, message) using the latest matching run — never an older green run."""
    if not isinstance(runs, list) or any(not isinstance(item, dict) for item in runs):
        return (False, "Malformed workflow_runs payload from GitHub Actions API.")

    expected_sha = expected_sha.strip()
    if not expected_sha:
        return (False, "Expected commit SHA is empty.")

    matching = [
        run
        for run in runs
        if run.get("head_sha") == expected_sha
        and run.get("head_branch") == expected_branch
        and run.get("event") in allowed_events
    ]
    if not matching:
        return (
            False,
            f"No matching validate.yml run found for {expected_branch}@{expected_sha} "
            f"(allowed events: {', '.join(allowed_events)}). "
            "If HEAD is a [skip ci] commit, run 'Validate caption changes' manually on "
            f"{expected_branch} via workflow_dispatch and wait for it to succeed before releasing.",
        )

    latest = max(matching, key=_run_sort_key)
    run_number = latest.get("run_number")
    run_attempt = latest.get("run_attempt")
    run_id = latest.get("id")
    event = latest.get("event")
    status = latest.get("status")
    conclusion = latest.get("conclusion")
    label = (
        f"run #{run_number} (attempt {run_attempt}, id={run_id}, event={event}, "
        f"{expected_branch}@{expected_sha})"
    )

    if status != "completed":
        return (
            False,
            f"Latest validation {label} is not completed (status={status!r}, "
            f"conclusion={conclusion!r}). Wait for it to finish before releasing.",
        )

    if conclusion != "success":
        return (
            False,
            f"Latest validation {label} did not succeed (conclusion={conclusion!r}). "
            f"Fix or re-run 'Validate caption changes' on {expected_branch} before releasing.",
        )

    return (True, f"Verified latest source validation: {label} completed with success.")


def fetch_workflow_runs(
    repo: str,
    workflow: str,
    branch: str,
    head_sha: str,
    token: str,
    api_base: str = "https://api.github.com",
) -> list[dict]:
    """Fetch workflow runs for a branch/SHA from the GitHub Actions REST API."""
    base = api_base.rstrip("/")
    repo_part = urllib.parse.quote(repo, safe="/")
    workflow_part = urllib.parse.quote(workflow, safe="")
    collected: list[dict] = []

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "Anchored-Captions-Release-Check",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    for page in range(1, MAX_PAGES + 1):
        query = urllib.parse.urlencode(
            {
                "branch": branch,
                "head_sha": head_sha,
                "per_page": 100,
                "page": page,
            }
        )
        url = f"{base}/repos/{repo_part}/actions/workflows/{workflow_part}/runs?{query}"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                if response.status != 200:
                    raise RuntimeError(f"GitHub Actions API returned HTTP {response.status} for {url}")
                raw = response.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"GitHub Actions API HTTP {exc.code}: {exc.reason}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"GitHub Actions API request failed: {exc.reason}") from exc
        except OSError as exc:
            raise RuntimeError(f"GitHub Actions API network error: {exc}") from exc

        try:
            payload = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"GitHub Actions API returned invalid JSON: {exc}") from exc

        if not isinstance(payload, dict) or not isinstance(payload.get("workflow_runs"), list):
            raise RuntimeError("GitHub Actions API response missing workflow_runs list.")

        page_runs = payload["workflow_runs"]
        if any(not isinstance(item, dict) for item in page_runs):
            raise RuntimeError("GitHub Actions API workflow_runs contains non-object entry.")

        collected.extend(page_runs)
        total_count = payload.get("total_count")
        if not page_runs or (isinstance(total_count, int) and len(collected) >= total_count):
            break

    return collected


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify the latest validate.yml run for a commit completed with success."
    )
    parser.add_argument("--repo", required=True, help="owner/repo")
    parser.add_argument("--workflow", default="validate.yml", help="Workflow filename or ID")
    parser.add_argument("--branch", default="main", help="Expected head branch")
    parser.add_argument("--sha", default=os.environ.get("GITHUB_SHA", ""), help="Full commit SHA")
    parser.add_argument("--api-base", default="https://api.github.com", help="GitHub API base URL")
    args = parser.parse_args(argv)

    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
    try:
        runs = fetch_workflow_runs(
            repo=args.repo,
            workflow=args.workflow,
            branch=args.branch,
            head_sha=args.sha.strip(),
            token=token,
            api_base=args.api_base,
        )
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    ok, message = evaluate_runs(runs, expected_sha=args.sha, expected_branch=args.branch)
    stream = sys.stdout if ok else sys.stderr
    print(message, file=stream)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
