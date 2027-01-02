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
@pytest.mark.parametrize("field", ["framework_commit", "upstream_commit"])
def test_task_pass_tracks_source_revision(tmp_path, group, import_run, commit, field):
    inputs = matrix.load()
    scope, _, results, lock, compat, _ = inputs
    case = scope["cases"][0]
    case["id"] = "fixture"
    run_id = ("example:" if group == "example_runs" else "") + case["id"] + ":cuda"
    case["backends"]["cuda"] = {"status": "bounded_pass", "run_id": run_id, "scope": "fixture"}
    record = {"kind": "example", "backend": "jittor", "device": "cuda", "hardware": "fixture",
              "exit_code": 0, "upstream_commit": lock["commit"],
              "framework_commit": compat["framework_source"]["commit"],
              "upstream_path": case["example"], "suite": case["example"] + "/train.py"}
    if group == "official_runs":
        record["nodes"] = ["test"]
    runs = results.setdefault(group, {})
    runs[run_id] = record
    path = tmp_path / "run.json"
    args = (path, case["id"], "cuda", None, scope, results, lock, compat)
    if commit:
        record[field] = commit
    else:
        del record[field]
    with pytest.raises(ValueError, match=field):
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
        revision = f"`{commit}`" if commit else matrix.LABELS[lang]["unrecorded"]
        framework_label = "Jittor 提交" if lang == "zh" else "Jittor commit "
        assert ("torchvision " if field == "upstream_commit" else framework_label) + revision in line
        assert ("设备数 未记录" if lang == "zh" else "device count unrecorded") in line
    path.write_text(json.dumps(dict(record, device_count=2)))
    with pytest.raises(ValueError, match=field):
        import_run(*args)

    assert case["backends"]["cuda"]["status"] == "historical_pass"
    current = dict(record, framework_commit=compat["framework_source"]["commit"],
                   upstream_commit=lock["commit"], device_count=2)
    path.write_text(json.dumps(current))
    import_run(*args)
    matrix.check(*inputs)
    claim = case["backends"]["cuda"]
    assert claim["status"] == "bounded_pass"
    assert runs[claim["run_id"]] == current
    assert runs[run_id] == record
    for lang in ("zh", "en"):
        page = matrix.validation_page(*inputs, lang)
        line = next(line for line in page.splitlines() if claim["run_id"] in line)
        assert f"torchvision `{lock['commit']}`" in line
        assert ("设备数 2" if lang == "zh" else "device count 2") in line


@pytest.mark.parametrize("group,import_run", [
    ("official_runs", matrix.record_case),
    ("example_runs", matrix.record_example),
])
@pytest.mark.parametrize("fields", [
    {}, {"device_count": None}, {"device_count": 0}, {"device_count": -1},
    {"device_count": True}, {"device_count": 1.0}, {"device_count": "2"},
], ids=["missing", "null", "zero", "negative", "bool", "float", "string"])
def test_task_device_count(tmp_path, group, import_run, fields):
    inputs = matrix.load()
    scope, _, results, lock, compat, _ = inputs
    case = scope["cases"][0]
    case["backends"]["cpu"] = {"status": "unverified"}
    record = {"kind": "example", "backend": "jittor", "device": "cpu", "hardware": "fixture",
              "exit_code": 0, "upstream_commit": lock["commit"],
              "suite": case["example"] + "/train.py", "upstream_path": case["example"],
              "framework_commit": compat["framework_source"]["commit"], **fields}
    if group == "official_runs":
        record["nodes"] = ["test"]
    path = tmp_path / "run.json"
    args = (path, case["id"], "cpu", None, scope, results, lock, compat)
    path.write_text(json.dumps(record))
    with pytest.raises(ValueError, match="device_count"):
        import_run(*args)
    assert case["backends"]["cpu"] == {"status": "unverified"}

    path.write_text(json.dumps(dict(record, device_count=1)))
    import_run(*args)
    matrix.check(*inputs)
    claim = case["backends"]["cpu"]
    results[group][claim["run_id"]] = record
    for status in ("bounded_pass", "historical_pass"):
        claim["status"] = status
        with pytest.raises(ValueError, match="device_count"):
            matrix.check(*inputs)


@pytest.mark.parametrize("stage", ["import", "bounded_pass", "historical_pass"])
@pytest.mark.parametrize("field,value", [
    pytest.param("backend", None, id="missing-backend"),
    pytest.param("backend", "torch", id="wrong-backend"),
    ("failed", 1), ("errors", 1), ("skipped", 1),
    pytest.param("nodes", None, id="missing-nodes"),
    pytest.param("nodes", [], id="empty-nodes"),
    pytest.param("nodes", "test", id="not-a-list"),
    pytest.param("nodes", [" "], id="blank-node"),
])
def test_official_task_rejects_invalid_evidence(tmp_path, stage, field, value):
    inputs = matrix.load()
    scope, _, results, lock, compat, _ = inputs
    case = scope["cases"][0]
    case["backends"]["cpu"] = {"status": "unverified"}
    record = {"backend": "jittor", "suite": case["example"] + "/train.py",
              "device": "cpu", "hardware": "fixture",
              "device_count": 1, "nodes": ["test"], "exit_code": 0, "failed": 0, "skipped": 0, "errors": 0,
              "upstream_commit": lock["commit"], "framework_commit": compat["framework_source"]["commit"]}
    path = tmp_path / "run.json"
    args = (path, case["id"], "cpu", None, scope, results, lock, compat)
    invalid = record.copy()
    if value is None:
        del invalid[field]
    else:
        invalid[field] = value
    if stage == "import":
        path.write_text(json.dumps(invalid))
        with pytest.raises(ValueError, match=field):
            matrix.record_case(*args)
        assert case["backends"]["cpu"] == {"status": "unverified"}
        return

    path.write_text(json.dumps(record))
    matrix.record_case(*args)
    claim = case["backends"]["cpu"]
    assert claim["status"] == "bounded_pass"
    claim["status"] = stage
    matrix.check(*inputs)
    results["official_runs"][claim["run_id"]] = invalid
    with pytest.raises(ValueError, match=field):
        matrix.check(*inputs)


@pytest.mark.parametrize("duplicate", ["fixture:cpu", "unreferenced"])
def test_task_run_ids_are_unique_across_evidence_groups(duplicate):
    inputs = matrix.load()
    scope, tasks, results, lock, compat, _ = inputs
    case = scope["cases"][0]
    record = {"exit_code": 0, "hardware": "fixture", "device_count": 1,
              "upstream_commit": lock["commit"], "framework_commit": compat["framework_source"]["commit"]}
    official = dict(record, device="cpu", backend="jittor", suite=case["example"], nodes=["test"])
    example = dict(record, device="cuda", kind="example", upstream_path=case["example"])
    results.setdefault("official_runs", {})["fixture:cpu"] = official
    results.setdefault("example_runs", {})["example:fixture:cuda"] = example
    case["backends"]["cpu"] = {"status": "historical_pass", "run_id": "fixture:cpu", "scope": "test"}
    case["backends"]["cuda"] = {"status": "bounded_pass", "run_id": "example:fixture:cuda", "scope": "test"}
    matrix.check(*inputs)
    for lang, words in matrix.LABELS.items():
        title = tasks[case["example"]][lang]
        page = matrix.support_page(*inputs, lang)
        row = next(line for line in page.splitlines() if line.startswith(f"| [{title}]"))
        cpu, cuda = row.split("|")[2:4]
        assert words["official_run"] in cpu
        assert words["example_run"] in cuda

    results["official_runs"][duplicate] = official
    results["example_runs"][duplicate] = example
    with pytest.raises(ValueError, match="duplicate task run ID: " + duplicate):
        matrix.check(*inputs)


@pytest.mark.parametrize("import_run", [matrix.record_case, matrix.record_example])
@pytest.mark.parametrize("status", ["bounded_pass", "historical_pass"])
@pytest.mark.parametrize("swap", ["device", "task"])
def test_task_rejects_borrowed_run(tmp_path, import_run, status, swap):
    inputs = matrix.load()
    scope, _, results, lock, compat, _ = inputs
    source, other = scope["cases"][:2]
    source["backends"]["cpu"] = {"status": "unverified"}
    record = {"device": "cpu", "device_count": 1, "hardware": "fixture", "exit_code": 0,
              "upstream_commit": lock["commit"], "framework_commit": compat["framework_source"]["commit"]}
    if import_run is matrix.record_case:
        script = source["example"] + "/train.py"
        record.update(backend="jittor", suite=script, suites={script: []}, nodes=[script + "::run"])
    else:
        record.update(kind="example", upstream_path=source["example"])
    path = tmp_path / "run.json"
    path.write_text(json.dumps(record))
    import_run(path, source["id"], "cpu", None, scope, results, lock, compat)
    claim = source["backends"]["cpu"]
    claim["status"] = status
    matrix.check(*inputs)

    target, device = (source, "cuda") if swap == "device" else (other, "cpu")
    target["backends"][device] = claim.copy()
    with pytest.raises(ValueError, match="device" if swap == "device" else "upstream path"):
        matrix.check(*inputs)


@pytest.mark.parametrize("fields", [
    pytest.param({"kind": "example"}, id="missing-example-path"),
    pytest.param({}, id="missing-suite"),
    pytest.param({"suite": "smoke"}, id="suite-only"),
    pytest.param({"suite": "references/classification_extra/train.py"}, id="same-prefix"),
    pytest.param({"suite": "references/classification/../detection/train.py"}, id="parent"),
    pytest.param({"suite": "references/classification/train.py", "upstream_path": "references/detection"},
                 id="conflicting-example"),
    pytest.param({"suite": "references/classification/train.py", "suites": {"references/detection/train.py": []}},
                 id="conflicting-suites"),
])
def test_task_requires_matching_path_on_import_and_check(tmp_path, fields):
    inputs = matrix.load()
    scope, _, results, lock, compat, _ = inputs
    case = next(c for c in scope["cases"] if c["example"] == "references/classification")
    case["backends"]["cpu"] = {"status": "unverified"}
    record = {"device": "cpu", "device_count": 1, "hardware": "fixture", "exit_code": 0,
              "upstream_commit": lock["commit"], "framework_commit": compat["framework_source"]["commit"],
              "backend": "jittor", "nodes": ["test"], **fields}
    group, import_run = (("example_runs", matrix.record_example) if "kind" in fields
                         else ("official_runs", matrix.record_case))
    path = tmp_path / "run.json"
    path.write_text(json.dumps(record))
    with pytest.raises(ValueError, match="upstream path"):
        import_run(path, case["id"], "cpu", None, scope, results, lock, compat)
    assert case["backends"]["cpu"] == {"status": "unverified"}

    results.setdefault(group, {})["fixture"] = record
    case["backends"]["cpu"] = {"status": "bounded_pass", "run_id": "fixture", "scope": "fixture"}
    with pytest.raises(ValueError, match="upstream path"):
        matrix.check(*inputs)


def suite_record(lock, compat, suites, name="smoke"):
    return {"backend": "jittor", "suite": name, "device": "cpu", "hardware": "fixture",
            "suites": {name: suites["suites"][name]}, "nodes": ["test"], "exit_code": 0,
            "upstream_commit": lock["commit"], "framework_commit": compat["framework_source"]["commit"]}


@pytest.mark.parametrize("nodes", [None, [], "test", ["test", " \t"], ["test", 1]],
                         ids=["missing", "empty", "string", "blank-id", "non-string-id"])
def test_suite_rejects_invalid_nodes(tmp_path, nodes):
    inputs = matrix.load()
    _, _, results, lock, compat, suites = inputs
    record = suite_record(lock, compat, suites)
    if nodes is None:
        del record["nodes"]
    else:
        record["nodes"] = nodes
    path = tmp_path / "run.json"
    path.write_text(json.dumps(record))
    results["suites"] = {}
    with pytest.raises(ValueError, match="nodes"):
        matrix.record_suite(path, "cpu", None, results, lock, compat, suites)
    assert not results["suites"]
    assert not matrix.suite_ok(record)
    results["suites"]["smoke:cpu"] = record
    with pytest.raises(ValueError, match="nodes"):
        matrix.check(*inputs)
    results["suites"].clear()
    results["historical_suites"] = {"smoke:cpu@" + record["framework_commit"]: record}
    with pytest.raises(ValueError, match="historical"):
        matrix.check(*inputs)


@pytest.mark.parametrize("backend", [None, "torch"], ids=["missing", "torch"])
@pytest.mark.parametrize("exit_code", [0, 1], ids=["passing", "partial"])
def test_current_suite_requires_jittor_backend(tmp_path, backend, exit_code):
    inputs = matrix.load()
    _, _, results, lock, compat, suites = inputs
    record = suite_record(lock, compat, suites)
    record["exit_code"] = exit_code
    if backend is None:
        del record["backend"]
    else:
        record["backend"] = backend
    path = tmp_path / "run.json"
    path.write_text(json.dumps(record))
    results["suites"] = {}
    with pytest.raises(ValueError, match="backend"):
        matrix.record_suite(path, "cpu", None, results, lock, compat, suites)
    assert not results["suites"]
    results["suites"]["smoke:cpu"] = record
    with pytest.raises(ValueError, match="backend"):
        matrix.check(*inputs)


@pytest.mark.parametrize("name,selection", [
    ("unknown", {"unknown": ["test/test_architecture_ops.py"]}),
    ("models", {"smoke": ["test/test_architecture_ops.py"]}),
    ("models", {"models": ["test/test_architecture_ops.py"]}),
    ("smoke", None),
    ("smoke", {"smoke": ["test/test_architecture_ops.py"], "models": ["test/test_models.py"]}),
], ids=["unknown", "relabeled", "wrong-path", "missing", "extra-suite"])
def test_current_suite_requires_declared_selection(tmp_path, name, selection):
    inputs = matrix.load()
    _, _, results, lock, compat, suites = inputs
    record = suite_record(lock, compat, suites)
    record["suite"] = name
    if selection is None:
        del record["suites"]
    else:
        record["suites"] = selection
    path = tmp_path / "run.json"
    path.write_text(json.dumps(record))
    results["suites"] = {}
    with pytest.raises(ValueError, match="suite"):
        matrix.record_suite(path, "cpu", None, results, lock, compat, suites)
    assert not results["suites"]
    results["suites"][name + ":cpu"] = record
    with pytest.raises(ValueError, match="suite"):
        matrix.check(*inputs)


def test_current_suite_key_matches_selection(tmp_path):
    inputs = matrix.load()
    _, _, results, lock, compat, suites = inputs
    record = suite_record(lock, compat, suites, "models")
    path = tmp_path / "run.json"
    path.write_text(json.dumps(record))
    matrix.record_suite(path, "cpu", None, results, lock, compat, suites)
    matrix.check(*inputs)
    results["suites"]["smoke:cpu"] = results["suites"].pop("models:cpu")
    with pytest.raises(ValueError, match="suite record key"):
        matrix.check(*inputs)


@pytest.mark.parametrize("commit", [None, "a" * 40], ids=["missing", "stale"])
def test_current_suite_requires_pinned_framework(tmp_path, commit):
    inputs = matrix.load()
    _, _, results, lock, compat, suites = inputs
    record = suite_record(lock, compat, suites)
    if commit:
        record["framework_commit"] = commit
    else:
        del record["framework_commit"]
    path = tmp_path / "run.json"
    path.write_text(json.dumps(record))
    args = (path, "cpu", None, results, lock, compat, suites)
    with pytest.raises(ValueError, match="framework_commit"):
        matrix.record_suite(*args)
    results.setdefault("suites", {})["smoke:cpu"] = record
    with pytest.raises(ValueError, match="framework_commit"):
        matrix.check(*inputs)
    # A matching import must not overwrite an unarchived run from an earlier pin.
    path.write_text(json.dumps(dict(record, framework_commit=compat["framework_source"]["commit"])))
    with pytest.raises(ValueError, match="framework_commit"):
        matrix.record_suite(*args)
    assert results["suites"]["smoke:cpu"] == record


@pytest.mark.parametrize("outcome,status", [
    ({"exit_code": 0}, "bounded_pass"),
    ({"exit_code": 0, "errors": 1, "passed": 0}, "partial"),
    ({"exit_code": 2}, "partial"),
    ({}, "partial"),
    ({"exit_code": 0, "not_applicable": [{"node": "other", "reason": "requires CUDA"}]}, "bounded_pass"),
    ({"exit_code": 1, "not_applicable": [{"node": "other", "reason": "requires CUDA"}]}, "partial"),
    ({"exit_code": 0, "not_applicable": [{"node": "other"}]}, "partial"),
])
def test_current_suite_outcome(tmp_path, outcome, status):
    inputs = matrix.load()
    _, _, results, lock, compat, suites = inputs
    record = suite_record(lock, compat, suites)
    del record["exit_code"]
    record.update({"collected": 1, "passed": 1, "errors": 0, "device_count": 1, **outcome})
    results["suites"] = {}
    path = tmp_path / "run.json"
    path.write_text(json.dumps(record))
    matrix.record_suite(path, "cpu", None, results, lock, compat, suites)
    matrix.check(*inputs)
    assert results["suites"]["smoke:cpu"] == record
    for lang in ("zh", "en"):
        label = matrix.LABELS[lang][status]
        row = next(line for line in matrix.support_page(*inputs, lang).splitlines() if "#unit-tests" in line)
        assert f"[{label}](validation" in row.split("|")[2]
        page = matrix.validation_page(*inputs, lang)
        assert f"| CPU | {label} ·" in page
        detail = next(line for line in page.splitlines() if "`smoke`" in line)
        assert f"`smoke` · {label} ·" in detail
        assert ("设备数 1" if lang == "zh" else "device count 1") in detail
        exit_label = "pytest 退出码" if lang == "zh" else "pytest exit code"
        assert f"{exit_label} {record.get('exit_code', '—')}" in detail


def test_suite_history_survives_repin_and_rerun(tmp_path):
    inputs = matrix.load()
    scope, _, results, lock, compat, suites = inputs
    old = compat["framework_source"]["commit"]
    record = {"backend": "jittor", "suite": "smoke", "device": "ascend", "hardware": "fixture",
              "nodes": ["one", "two"], "passed": 2, "exit_code": 0,
              "upstream_commit": lock["commit"], "framework_commit": old}
    results["suites"] = {"smoke:ascend": record}
    for case in scope["cases"]:
        for claim in case["backends"].values():
            if claim["status"] == "bounded_pass":
                claim["status"] = "historical_pass"
    new = "b" * 40
    compat["framework_source"]["commit"] = new
    with pytest.raises(ValueError, match="framework_commit"):
        matrix.check(*inputs)
    results["historical_suites"] = {"smoke:ascend@" + old: results["suites"].pop("smoke:ascend")}
    matrix.check(*inputs)
    for lang, label in (("zh", "通过（历史记录）"), ("en", "Passed (historical)")):
        row = next(line for line in matrix.support_page(*inputs, lang).splitlines() if "#unit-tests" in line)
        assert label in row and old[:12] in row
        line = next(line for line in matrix.validation_page(*inputs, lang).splitlines() if "`smoke`" in line)
        assert label in line and old in line and lock["commit"][:12] in line

    path = tmp_path / "run.json"
    current = dict(record, framework_commit=new, nodes=["new"], passed=1,
                   suites={"smoke": suites["suites"]["smoke"]})
    path.write_text(json.dumps(current))
    matrix.record_suite(path, "ascend", None, results, lock, compat, suites)
    matrix.check(*inputs)
    assert results["historical_suites"]["smoke:ascend@" + old] == record
    for lang in ("zh", "en"):
        words = matrix.LABELS[lang]
        row = next(line for line in matrix.support_page(*inputs, lang).splitlines() if "#unit-tests" in line)
        assert f'[{words["bounded_pass"]}]' in row and words["selected_nodes"] % 1 in row
        assert words["historical_pass"] in row and words["selected_nodes"] % 2 in row
        page = matrix.validation_page(*inputs, lang)
        assert old in page and new in page
    results["suites"]["smoke:ascend"]["failed"] = 1
    row = next(line for line in matrix.support_page(*inputs, "en").splitlines() if "#unit-tests" in line)
    assert "Partially verified" in row and "Passed (historical)" in row
    record["failed"] = 1
    with pytest.raises(ValueError, match="historical"):
        matrix.check(*inputs)
    record["failed"] = 0
    del record["framework_commit"]
    with pytest.raises(ValueError, match="framework_commit"):
        matrix.check(*inputs)


if __name__ == "__main__":
    unittest.main()
