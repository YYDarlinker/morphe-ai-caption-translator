import json, os, subprocess, sys, tempfile, unittest
import io
import re
import urllib.error
from unittest import mock
from pathlib import Path
from datetime import datetime
ROOT=Path(__file__).resolve().parents[2]
SCRIPT=ROOT/".github/scripts/validate_morphe_metadata.py"
sys.path.insert(0, str(ROOT / ".github/scripts"))
import verify_source_validation
class ReleaseContractTest(unittest.TestCase):
    def test_attest_precedes_anonymous_cdn_verification(self):
        workflow = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
        verify_bundle = workflow.index("- name: Verify final published bundle")
        attest = workflow.index("- name: Attest")
        verify_cdn = workflow.index("- name: Verify anonymous Manager source chain")
        self.assertLess(verify_bundle, attest)
        self.assertLess(attest, verify_cdn)

    def test_release_workflow_permissions_ordering_npm_and_retention(self):
        workflow = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
        self.assertIn("packages: read", workflow)
        self.assertIn("actions: read", workflow)
        self.assertNotIn("packages: write", workflow)
        reject_stale = workflow.index("- name: Reject stale release checkout")
        verify_source = workflow.index("- name: Verify successful source validation")
        setup_java = workflow.index("- name: Setup Java")
        preview = workflow.index("- name: Preview semantic release")
        self.assertLess(reject_stale, verify_source)
        self.assertLess(verify_source, setup_java)
        self.assertLess(setup_java, preview)
        self.assertIn("verify_source_validation.py", workflow)
        self.assertIn("npm ci --ignore-scripts --no-audit --no-fund --engine-strict", workflow)
        self.assertIn("retention-days: 90", workflow)
        self.assertNotIn("retention-days: 7", workflow)

    def test_validate_and_pr_workflows_hardened(self):
        validate_wf = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn("npm ci --ignore-scripts --no-audit --no-fund --engine-strict", validate_wf)
        self.assertIn("retention-days: 7", validate_wf)
        pr_wf = (ROOT / ".github/workflows/open_pull_request.yml").read_text(encoding="utf-8")
        self.assertIn("uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7", pr_wf)
        self.assertNotIn("uses: actions/checkout@v7", pr_wf)

    def _run(self, **overrides):
        base = {
            "id": 100,
            "run_number": 68,
            "run_attempt": 1,
            "head_sha": "a" * 40,
            "head_branch": "main",
            "event": "push",
            "status": "completed",
            "conclusion": "success",
            "created_at": "2027-01-02T10:00:00Z",
        }
        base.update(overrides)
        return base

    def test_source_validation_accepts_latest_push_or_dispatch_success(self):
        for event in ("push", "workflow_dispatch"):
            with self.subTest(event=event):
                ok, msg = verify_source_validation.evaluate_runs(
                    [self._run(event=event)], expected_sha="a" * 40
                )
                self.assertTrue(ok, msg)

    def test_source_validation_rejects_old_success_masked_by_newer_failure(self):
        runs = [
            self._run(id=101, run_number=68, conclusion="success"),
            self._run(id=102, run_number=69, conclusion="failure"),
        ]
        ok, msg = verify_source_validation.evaluate_runs(runs, expected_sha="a" * 40)
        self.assertFalse(ok)
        self.assertIn("#69", msg)
        self.assertIn("failure", msg)

    def test_source_validation_rejects_incomplete_or_non_success_latest(self):
        for status, conclusion in [
            ("in_progress", None),
            ("queued", None),
            ("completed", "cancelled"),
            ("completed", "skipped"),
        ]:
            with self.subTest(status=status, conclusion=conclusion):
                runs = [
                    self._run(id=101, run_number=68, conclusion="success"),
                    self._run(id=102, run_number=69, status=status, conclusion=conclusion),
                ]
                ok, _ = verify_source_validation.evaluate_runs(runs, expected_sha="a" * 40)
                self.assertFalse(ok)

    def test_source_validation_rejects_wrong_sha_branch_event_and_empty(self):
        cases = [
            ("empty", []),
            ("wrong_sha", [self._run(head_sha="b" * 40)]),
            ("wrong_branch", [self._run(head_branch="dev")]),
            ("pr_event", [self._run(event="pull_request")]),
            ("malformed_list", "not-a-list"),
            ("malformed_item", ["not-a-dict"]),
        ]
        for label, runs in cases:
            with self.subTest(label=label):
                ok, _ = verify_source_validation.evaluate_runs(runs, expected_sha="a" * 40)
                self.assertFalse(ok)

    def test_source_validation_fetch_fails_closed_on_errors(self):
        err = urllib.error.HTTPError("https://api.github.com/test", 403, "Forbidden", {}, io.BytesIO(b""))
        with mock.patch("urllib.request.urlopen", side_effect=err):
            with self.assertRaises(RuntimeError) as ctx:
                verify_source_validation.fetch_workflow_runs("o/r", "validate.yml", "main", "a" * 40, "tok")
            self.assertIn("403", str(ctx.exception))

        net_err = urllib.error.URLError("dns failure")
        with mock.patch("urllib.request.urlopen", side_effect=net_err):
            with self.assertRaises(RuntimeError):
                verify_source_validation.fetch_workflow_runs("o/r", "validate.yml", "main", "a" * 40, "tok")

        fake_resp = mock.MagicMock()
        fake_resp.status = 200
        fake_resp.read.return_value = b'{"total_count": 0}'
        fake_resp.__enter__.return_value = fake_resp
        with mock.patch("urllib.request.urlopen", return_value=fake_resp):
            with self.assertRaises(RuntimeError):
                verify_source_validation.fetch_workflow_runs("o/r", "validate.yml", "main", "a" * 40, "tok")

    def test_remote_source_retries_changelog_and_fails_fast_on_hash(self):
        script = (ROOT / ".github/scripts/verify_remote_source.py").read_text(encoding="utf-8")
        loop_body = script[script.index("for attempt in range("):script.index("v=manifest[\"version\"]")]
        self.assertIn("CHANGELOG.md", loop_body)
        self.assertNotIn("EXPECTED_ASSET_SHA256", loop_body)

    def test_version_gate_before_prepare(self):
        workflow = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
        self.assertIn("EXPECTED_RELEASE_VERSION: ${{ inputs.expected_version }}", workflow)
        plugins = json.loads((ROOT / ".releaserc").read_text(encoding="utf-8"))["plugins"]
        config = next(p[1] for p in plugins if p[0] == "@semantic-release/exec")
        self.assertEqual(config["verifyReleaseCmd"],
                         'python3 .github/scripts/verify_expected_version.py "${nextRelease.version}"')
        for expected, actual, ok in [
            ("2.1.0", "2.1.0", True), ("2.1.0", "3.0.0", False),
            ("2.1.0", "2.0.4", False), ("", "2.1.0", False),
            ("v2.1.0", "2.1.0", False), ("2.1.0", "2.1.0-dev.1", False),
        ]:
            with self.subTest(expected=expected, actual=actual):
                result = subprocess.run(
                    [sys.executable, str(SCRIPT.with_name("verify_expected_version.py")), actual],
                    env=dict(os.environ, EXPECTED_RELEASE_VERSION=expected), capture_output=True)
                self.assertEqual(result.returncode, 0 if ok else 1, result.stderr)
                if not ok:
                    self.assertTrue(result.stdout)

    def validate(self, mutate=None, mutate_files=None, mode='release'):
        temporary=ROOT/'work/temp'
        temporary.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=temporary) as tmp:
            dst=Path(tmp)
            for name in ("patches-bundle.json","patches-list.json","gradle.properties","CHANGELOG.md"):
                (dst/name).write_bytes((ROOT/name).read_bytes())
            data=json.loads((dst/"patches-bundle.json").read_text(encoding="utf-8"))
            version=data["version"]
            patch_list=dst/'patches-list.json'
            patches=json.loads(patch_list.read_text(encoding='utf-8'))
            patches['version']=version
            patch_list.write_text(json.dumps(patches),encoding='utf-8')
            prop=dst/'gradle.properties'
            prop.write_text(re.sub(r'^[ \t]*version[ \t]*=.*$', 'version='+version, prop.read_text(), flags=re.M),encoding='utf-8')
            if mutate: mutate(data)
            (dst/"patches-bundle.json").write_text(json.dumps(data),encoding="utf-8")
            if mutate_files: mutate_files(dst)
            env=dict(os.environ,GITHUB_REPOSITORY="YYDarlinker/morphe-ai-caption-translator")
            return subprocess.run([sys.executable,str(SCRIPT),version,'--mode',mode],cwd=dst,env=env,capture_output=True).returncode
    def test_coherent_release_fixture(self): self.assertEqual(0,self.validate())
    def test_prepare_persists_the_release_identity_for_later_gradle_publish(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'work/temp') as tmp:
            dst=Path(tmp)
            (dst/'patches-bundle.json').write_text(json.dumps({'version':'1.5.9','created_at':'2026-10-30T03:00:00Z'}),encoding='utf-8')
            properties='version = 1.5.9\ncaptionBuildId = local-1.5.8-reading1\norg.gradle.caching = true\n'
            (dst/'gradle.properties').write_text(properties,encoding='utf-8')
            result=subprocess.run([sys.executable,str(ROOT/'.github/scripts/normalize_release_metadata.py'),'1.5.9'],cwd=dst,capture_output=True)
            self.assertEqual(0,result.returncode,result.stderr.decode())
            # The publisher launches a separate Gradle process without prepare's -P override.
            self.assertEqual(properties.replace('local-1.5.8-reading1','release-1.5.9'),(dst/'gradle.properties').read_text(encoding='utf-8'))
            self.assertEqual('2026-10-30T03:00:00',json.loads((dst/'patches-bundle.json').read_text())['created_at'])
    def test_published_allows_newer_local_source(self):
        self.assertEqual(0,self.validate(mutate_files=lambda p:(p/'gradle.properties').write_text('version=9.9.9\n'),mode='published'))
    def test_release_rejects_newer_local_source(self):
        self.assertNotEqual(0,self.validate(mutate_files=lambda p:(p/'gradle.properties').write_text('version=9.9.9\n')))
    def test_reject_duplicate_patch_names(self):
        def duplicate(dst):
            p=dst/"patches-list.json";data=json.loads(p.read_text(encoding="utf-8"));data["patches"].append(data["patches"][0]);p.write_text(json.dumps(data),encoding="utf-8")
        self.assertNotEqual(0,self.validate(mutate_files=duplicate))
    def test_reject_second_public_patch(self):
        def second(dst):
            p=dst/"patches-list.json";data=json.loads(p.read_text(encoding="utf-8"));extra=json.loads(json.dumps(data["patches"][0]));extra["name"]="Remember caption selection";data["patches"].append(extra);p.write_text(json.dumps(data),encoding="utf-8")
        self.assertNotEqual(0,self.validate(mutate_files=second))
    def test_reject_utc_suffix(self): self.assertNotEqual(0,self.validate(lambda d:d.update(created_at=d["created_at"]+"Z")))
    def test_reject_old_repository(self): self.assertNotEqual(0,self.validate(lambda d:d.update(download_url=d["download_url"].replace("morphe-ai-caption-translator","youtube-ai-caption-translator"))))
    def test_reject_mismatched_version(self): self.assertNotEqual(0,self.validate(lambda d:d.update(version="9.9.9")))
    def test_reject_missing_download(self): self.assertNotEqual(0,self.validate(lambda d:d.pop("download_url")))
    def test_reject_conflict(self):
        self.assertNotEqual(0,self.validate(mutate_files=lambda p:(p/"gradle.properties").write_text("<<<<<<< HEAD\nversion = 1.0.6\n=======\nversion = 1.0.6\n>>>>>>> other\n")))
    def test_reject_duplicate_version(self):
        self.assertNotEqual(0,self.validate(mutate_files=lambda p:(p/"gradle.properties").write_text((p/"gradle.properties").read_text()+"\nversion = 1.0.6\n")))
    def test_reject_stale_changelog(self):
        self.assertNotEqual(0,self.validate(mutate_files=lambda p:(p/"CHANGELOG.md").write_text("## [0.0.0] stale\n")))
    def test_reject_literal_newline(self):
        self.assertNotEqual(0,self.validate(lambda d:d.update(description=d["description"]+"`n")))
    def test_reject_impossible_date(self):
        self.assertNotEqual(0,self.validate(lambda d:d.update(created_at="2026-02-31T12:00:00")))
if __name__=="__main__": unittest.main()
