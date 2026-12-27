"""Exercise the runner and its pytest child with isolated, same-version installs."""

import base64
import hashlib
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET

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
    (site / "torch.py").write_text(
        "import jittor\nfrom types import SimpleNamespace\nowner = jittor\n"
        "default = 'cpu'\n"
        "def set_default_device(device):\n    global default\n    default = device\n"
        "def empty(size): return SimpleNamespace(device=SimpleNamespace(type=default))\n"
        "cuda = SimpleNamespace(get_device_name=lambda: 'NVIDIA fixture')\n"
    )
    (site / "jittor/compat/shim.py").write_text("def namespace_owner(module): return module.owner\n")
    snapshot = tmp_path / "upstream/snapshot"
    snapshot.mkdir(parents=True)
    (tmp_path / "support").mkdir()
    (snapshot / "test_probe.py").write_text("def test_probe(): pass\n")
    (tmp_path / "support/upstream-suites.json").write_text(json.dumps({"suites": {"smoke": ["test_probe.py"]}}))
    for file in ("compatibility.json", "upstream/lock.json"):
        (tmp_path / file).write_bytes((runner.ROOT / file).read_bytes())
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "measured_hardware", lambda device: ("fixture", ""))
    monkeypatch.setenv("PYTHONPATH", str(site))
    monkeypatch.setenv("PYTEST_DISABLE_PLUGIN_AUTOLOAD", "1")
    return pin, site, tmp_path / "run.json"


def test_cpu_probe_ignores_visible_accelerators(monkeypatch):
    def probe(command, **kwargs):
        assert command == ["lscpu"]
        return subprocess.CompletedProcess(command, 0, "Model name:   Example CPU\n")

    monkeypatch.setattr(runner.subprocess, "run", probe)
    assert runner.measured_hardware("cpu")[0] == "Example CPU"


def test_cuda_smoke_selects_device_before_collection(suite):
    _, _, evidence = suite
    (runner.ROOT / "upstream/snapshot/test_probe.py").write_text(
        "import torch\nvalue = torch.empty(1)\n"
        "def test_probe(): assert value.device.type == 'cuda'\n"
    )
    assert runner.main(["--device", "cuda", "--evidence", str(evidence)]) == 0
    report = json.loads(evidence.read_text())
    assert report["device"] == "cuda"
    assert report["hardware"] == "NVIDIA fixture"


def test_cuda_smoke_rejects_cpu_placement(suite):
    _, site, evidence = suite
    with (site / "torch.py").open("a") as f:
        f.write("def set_default_device(device): pass\n")
    evidence.write_text("previous")
    with pytest.raises(SystemExit, match="2"):
        runner.main(["--device", "cuda", "--evidence", str(evidence)])
    assert evidence.read_text() == "previous"


def test_pinned_suite(suite, capfd):
    pin, _, evidence = suite
    assert runner.main(["--evidence", str(evidence)]) == 0
    summary = capfd.readouterr().out.splitlines()[-1]
    assert summary == "exit 0, 1 collected, 1 passed, 0 failed, 0 errors, 0 skipped"
    record = json.loads(evidence.read_text())
    assert record["passed"] == 1
    assert record["framework_commit"] == pin["commit"]
    sources = record["framework_sources"]
    assert sources["jittor"]["url"].endswith("/" + pin["commit"])
    assert sources["jittor"]["subdirectory"] is None
    assert sources["jittor-compat"] == dict(sources["jittor"], subdirectory="compat")


def test_summary_reports_setup_error(suite, capfd):
    _, _, evidence = suite
    (runner.ROOT / "upstream/snapshot/test_probe.py").write_text(
        "def setup_function(): raise RuntimeError('setup failed')\n"
        "def test_probe(): pass\n"
    )
    assert runner.main(["--evidence", str(evidence)]) == 1
    record = json.loads(evidence.read_text())
    assert record["exit_code"] == record["errors"] == 1
    assert record["failed"] == record["skipped"] == 0
    summary = capfd.readouterr().out.splitlines()[-1]
    assert summary == "exit 1, 1 collected, 0 passed, 0 failed, 1 error, 0 skipped"


def test_suite_rerun_replaces_both_reports(suite, monkeypatch):
    _, _, evidence = suite
    monkeypatch.chdir(evidence.parent)
    sidecar = evidence.with_suffix(".json.junit.xml")
    for name in ("test_first", "test_second"):
        (runner.ROOT / "upstream/snapshot/test_probe.py").write_text(f"def {name}(): pass\n")
        assert runner.main(["--evidence", evidence.name]) == 0
        assert json.loads(evidence.read_text())["nodes"] == [f"test_probe::{name}"]
        assert [case.get("name") for case in ET.parse(sidecar).iter("testcase")] == [name]


@pytest.mark.parametrize("problem", ["--junitxml", "--junit-xml", "missing", "truncated"])
def test_no_fresh_junit_preserves_previous_evidence(suite, problem, capfd):
    _, _, evidence = suite
    sidecar = evidence.with_suffix(".json.junit.xml")
    evidence.write_text("previous")
    previous = '<testsuite><testcase classname="other" name="old_node"/></testsuite>'
    sidecar.write_text(previous)
    args = ["--evidence", str(evidence)]
    snapshot = runner.ROOT / "upstream/snapshot"
    if problem == "missing":
        # Exit the child successfully after runtime verification but before session finish.
        (snapshot / "test_probe.py").write_text("import os\ndef test_probe(): os._exit(0)\n")
    elif problem == "truncated":
        (snapshot / "conftest.py").write_text(
            "from pathlib import Path\ndef pytest_unconfigure(config):\n"
            "    Path(config.option.xmlpath).write_text('<testsuite>')\n"
        )
    else:
        args.append(f"--pytest-arg={problem}={evidence.parent / 'other.xml'}")
    with pytest.raises(SystemExit, match="2"):
        runner.main(args)
    assert "JUnit" in capfd.readouterr().err
    assert evidence.read_text() == "previous"
    assert sidecar.read_text() == previous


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
