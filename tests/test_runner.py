"""Exercise the runner and its pytest child with isolated, same-version installs."""

import base64
import hashlib
import json
import shutil

import pytest

from tools import run_upstream_tests as runner


@pytest.fixture
def suite(tmp_path, monkeypatch):
    pin = json.loads((runner.ROOT / "compatibility.json").read_text())["framework_source"]
    url = pin["repository"].replace("github.com", "codeload.github.com") + "/tar.gz/" + pin["commit"]
    site = tmp_path / "site"
    for name, entry, source in (
        ("jittor", "jittor/__init__.py", {"url": url}),
        ("jittor_compat", "jittor/compat/__init__.py", {"url": url, "subdirectory": "compat"}),
    ):
        package = site / entry
        package.parent.mkdir(parents=True)
        package.write_bytes(b"")
        info = site / f"{name}-{pin['version']}.dist-info"
        info.mkdir()
        (info / "METADATA").write_text(f"Name: {name}\nVersion: {pin['version']}\n")
        digest = base64.urlsafe_b64encode(hashlib.sha256(b"").digest()).decode().rstrip("=")
        (info / "RECORD").write_text(f"{entry},sha256={digest},0\n")
        (info / "direct_url.json").write_text(json.dumps(dict(source, archive_info={})))
    (site / "torch.py").write_text("import jittor\nowner = jittor\n")
    (site / "jittor/compat/shim.py").write_text("def namespace_owner(module): return module.owner\n")
    snapshot = tmp_path / "upstream/snapshot"
    snapshot.mkdir(parents=True)
    (tmp_path / "support").mkdir()
    (snapshot / "test_probe.py").write_text("def test_probe(): pass\n")
    (tmp_path / "support/upstream-suites.json").write_text(json.dumps({"suites": {"smoke": ["test_probe.py"]}}))
    for file in ("compatibility.json", "upstream/lock.json"):
        (tmp_path / file).write_bytes((runner.ROOT / file).read_bytes())
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "measured_hardware", lambda: ("fixture", ""))
    monkeypatch.setenv("PYTHONPATH", str(site))
    monkeypatch.setenv("PYTEST_DISABLE_PLUGIN_AUTOLOAD", "1")
    return pin, site, tmp_path / "run.json"


def test_pinned_suite(suite):
    pin, _, evidence = suite
    assert runner.main(["--evidence", str(evidence)]) == 0
    record = json.loads(evidence.read_text())
    assert record["passed"] == 1
    assert record["framework_commit"] == pin["commit"]
    sources = record["framework_sources"]
    assert sources["jittor"]["url"].endswith("/" + pin["commit"])
    assert sources["jittor"]["subdirectory"] is None
    assert sources["jittor-compat"] == dict(sources["jittor"], subdirectory="compat")


@pytest.mark.parametrize("problem", [
    "jittor", "jittor_compat", "missing", "malformed", "repository", "subdirectory",
    "missing-record", "modified", "shadow", "native",
])
def test_unverified_suite_preserves_previous_evidence(suite, problem, capfd):
    pin, site, evidence = suite
    name = "jittor" if problem == "jittor" else "jittor_compat"
    metadata = site / f"{name}-{pin['version']}.dist-info/direct_url.json"
    if problem in ("jittor", "jittor_compat"):
        metadata.write_text(metadata.read_text().replace(pin["commit"], "a" * 40))
    elif problem == "missing":
        metadata.unlink()
    elif problem == "malformed":
        metadata.write_text("null")
    elif problem == "repository":
        metadata.write_text(metadata.read_text().replace("github.com", "example.org"))
    elif problem == "subdirectory":
        metadata.write_text(metadata.read_text().replace('"compat"', '"other"'))
    elif problem == "missing-record":
        metadata.with_name("RECORD").unlink()
    elif problem == "modified":
        (site / "jittor/compat/__init__.py").write_text("# local edit")
    elif problem == "shadow":
        shutil.copytree(site / "jittor", site.parent / "upstream/snapshot/jittor")
    elif problem == "native":
        (site / "torch.py").write_text("owner = None")
    evidence.write_text("previous")
    with pytest.raises(SystemExit, match="2"):
        runner.main(["--evidence", str(evidence)])
    assert "cannot verify framework source" in capfd.readouterr().err
    assert evidence.read_text() == "previous"
    assert not evidence.with_suffix(".json.junit.xml").exists()
