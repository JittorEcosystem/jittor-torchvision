"""The task map, the scope model and the upstream snapshot have to agree."""

import hashlib
import json
import pathlib
import unittest

import pytest

from tools import support_matrix as matrix

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class TestSupport(unittest.TestCase):
    def test_every_task_is_an_upstream_example(self):
        tasks = load("support/tasks.json")
        lock = load("upstream/lock.json")
        self.assertEqual(set(tasks), set(lock["examples"]))
        for path, title in tasks.items():
            self.assertIn(lock["examples"][path], ("dir", "file"), path)
            self.assertTrue(title["zh"] and title["en"], path)

    def test_every_case_matches_a_task(self):
        scope = load("support/scope.json")
        tasks = load("support/tasks.json")
        keys = {case.get("example") for case in scope["cases"]}
        self.assertEqual(keys, set(tasks))

    def test_every_case_declares_every_backend(self):
        scope = load("support/scope.json")
        allowed = {"unverified", "bounded_pass", "historical_pass", "blocked", "not_applicable"}
        for case in scope["cases"]:
            self.assertEqual(set(case["backends"]), {"cpu", "cuda", "rocm", "ascend"}, case["id"])
            for device, claim in case["backends"].items():
                self.assertIn(claim["status"], allowed, (case["id"], device))

    def test_upstream_snapshot_matches_the_lock(self):
        lock = load("upstream/lock.json")
        root = ROOT / lock.get("snapshot_root", "upstream/snapshot")
        self.assertTrue(lock["files"], "the snapshot records no files")
        for rel, expected in lock["files"].items():
            path = root / rel
            self.assertTrue(path.is_file(), rel)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected, rel)
        licence = lock.get("license") or {}
        if licence:
            path = root / licence["path"]
            self.assertTrue(path.is_file(), licence["path"])

    def test_official_suites_name_snapshot_files(self):
        lock = load("upstream/lock.json")
        root = ROOT / lock.get("snapshot_root", "upstream/snapshot")
        suites = load("support/upstream-suites.json")["suites"]
        self.assertTrue(suites, "no official suite is selected")
        for name, paths in suites.items():
            self.assertTrue(paths, name)
            for rel in paths:
                self.assertTrue((root / rel.split("::", 1)[0]).is_file(), (name, rel))

    def test_lock_matches_the_compatibility_pin(self):
        lock = load("upstream/lock.json")
        compat = load("compatibility.json")
        self.assertEqual(lock["commit"], compat["upstream"]["commit"])
        self.assertEqual(lock["version"], compat["upstream"]["version"])


@pytest.mark.parametrize("group,import_run", [
    ("official_runs", matrix.record_case),
    ("example_runs", matrix.record_example),
])
@pytest.mark.parametrize("commit", [None, "a" * 40], ids=["missing", "stale"])
def test_task_pass_tracks_framework_revision(tmp_path, group, import_run, commit):
    inputs = matrix.load()
    scope, _, results, lock, compat, _ = inputs
    case = scope["cases"][0]
    case["id"] = "fixture"
    run_id = ("example:" if group == "example_runs" else "") + case["id"] + ":cuda"
    case["backends"]["cuda"] = {"status": "bounded_pass", "run_id": run_id, "scope": "fixture"}
    record = {"kind": "example", "backend": "jittor", "device": "cuda", "hardware": "fixture",
              "exit_code": 0, "nodes": ["test"], "upstream_commit": lock["commit"],
              "upstream_path": case["example"], "suite": "fixture"}
    runs = results.setdefault(group, {})
    runs[run_id] = record
    path = tmp_path / "run.json"
    args = (path, case["id"], "cuda", None, scope, results, lock, compat)
    if commit:
        record["framework_commit"] = commit
    with pytest.raises(ValueError, match="framework_commit"):
        matrix.check(*inputs)

    case["backends"]["cuda"]["status"] = "historical_pass"
    record["exit_code"] = 1
    with pytest.raises(ValueError, match="successful evidence"):
        matrix.check(*inputs)
    record["exit_code"] = 0
    matrix.check(*inputs)
    for lang in ("zh", "en"):
        label = matrix.LABELS[lang]["historical_pass"]
        assert f"[{label}](validation" in matrix.support_page(*inputs, lang)
        line = next(line for line in matrix.validation_page(*inputs, lang).splitlines() if run_id in line)
        assert (commit or matrix.LABELS[lang]["unknown_commit"]) in line
    path.write_text(json.dumps(record))
    with pytest.raises(ValueError, match="framework_commit"):
        import_run(*args)

    current = dict(record, framework_commit=compat["framework_source"]["commit"])
    path.write_text(json.dumps(current))
    import_run(*args)
    matrix.check(*inputs)
    claim = case["backends"]["cuda"]
    assert claim["status"] == "bounded_pass"
    assert runs[claim["run_id"]] == current
    assert runs[run_id] == record


if __name__ == "__main__":
    unittest.main()
