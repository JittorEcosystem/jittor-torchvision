#!/usr/bin/env python3
"""Run one selected official upstream suite from the pinned snapshot.

The snapshot under `upstream/snapshot/` is the provenance copy; the tests import
the pinned upstream package installed in this environment, never package code
copied into the repository. The evidence file is written outside the repository
and grants no support status by itself: review it and import with
`python tools/support_matrix.py --record-suite ... --device ...`.
"""

import argparse
import base64
import datetime
import hashlib
import importlib.metadata
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


def measured_hardware(device):
    """Do not label a CPU run with an accelerator visible on the same host."""
    import re
    if device == "cpu":
        try:
            out = subprocess.run(["lscpu"], capture_output=True, text=True, timeout=30,
                                 env=dict(os.environ, LC_ALL="C"), check=True).stdout
        except (OSError, subprocess.SubprocessError):
            return "", ""
        match = re.search(r"^Model name:[ \t]*(.+)$", out, re.MULTILINE)
        return (match.group(1).strip(), match.group(0)) if match else ("", "")
    for command in (["npu-smi", "info"],
                    ["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"]):
        try:
            out = subprocess.run(command, capture_output=True, text=True, timeout=30).stdout
        except Exception:
            continue
        match = re.search(r"\b(910[A-Z]?\d*[A-Z0-9-]*)\b", out)
        if match:
            return "Ascend " + match.group(1), out[:4000]
        match = re.search(r"(NVIDIA[^\n,]+)", out)
        if match:
            return match.group(1).strip(), out[:4000]
    return "", ""

ROOT = pathlib.Path(__file__).resolve().parents[1]


def installed_entry(dist, module):
    """Check the installed framework files against the installer's RECORD."""
    entry = module.replace(".", "/") + "/__init__.py"
    path = None
    for file in dist.files or ():
        if file.parts[0] not in ("jittor", "jittor_utils") or file.suffix == ".pyc":
            continue
        digest = hashlib.sha256(file.read_binary()).digest()
        expected = file.hash
        if (not expected or expected.mode != "sha256"
                or expected.value != base64.urlsafe_b64encode(digest).decode().rstrip("=")):
            raise ValueError(f"{file} differs from the installed {dist.name} RECORD")
        if str(file) == entry:
            path = file.locate().resolve()
    if not path:
        raise ValueError(f"{entry} missing from {dist.name} RECORD")
    return path


def verified_runtime(framework, package):
    """Bind both direct archive installs to the packages loaded by this process."""
    repository = framework["repository"].removeprefix("https://github.com/").rstrip("/")
    archive = f"https://codeload.github.com/{repository}/tar.gz/{framework['commit']}"
    sources, versions, entries = {}, {}, {}
    for name, module, subdir in (("jittor", "jittor", None), ("jittor-compat", "jittor.compat", "compat")):
        dist = importlib.metadata.distribution(name)
        source = json.loads(dist.read_text("direct_url.json") or "null")
        if (dist.version != framework["version"] or not isinstance(source, dict)
                or source.get("url") != archive or not isinstance(source.get("archive_info"), dict)
                or source.get("subdirectory") != subdir):
            raise ValueError(f"install {name} from the pinned archive in pyproject.toml")
        entries[module] = installed_entry(dist, module)
        versions[name] = dist.version
        sources[name] = {"url": source["url"], "subdirectory": subdir}

    # Match the snapshot's import order so a preloaded native torch cannot pass.
    import torch
    import jittor
    from jittor.compat.shim import namespace_owner

    for module, path in entries.items():
        if pathlib.Path(sys.modules[module].__file__).resolve() != path:
            raise ValueError(f"{module} did not load from the verified installation")
    if namespace_owner(torch) is not jittor:
        raise ValueError("torch is not owned by the verified Jittor runtime")
    try:
        versions[package] = importlib.metadata.version(package)
    except importlib.metadata.PackageNotFoundError:
        versions[package] = None
    return {"framework_commit": framework["commit"], "framework_sources": sources, "versions": versions}


def pytest_sessionstart(session):
    """Run inside the suite's pytest process, before collection changes imports."""
    import pytest

    pin = json.loads((ROOT / "compatibility.json").read_bytes())
    try:
        runtime = verified_runtime(pin["framework_source"], pin["upstream"]["package"])
    except (ImportError, ValueError, OSError, RuntimeError) as exc:
        raise pytest.UsageError(f"cannot verify framework source: {exc}") from exc

    # The official MaxViT tests construct their inputs without a device argument.
    device = os.environ["TV_SMOKE_DEVICE"]
    if device:
        import torch
        try:
            torch.set_default_device(device)
            actual = torch.empty(1).device.type
            if actual != device:
                raise ValueError(f"requested {device} but a default tensor is on {actual}")
            if device == "cuda":
                # nvidia-smi may list GPUs outside the pytest process's visible set.
                model = torch.cuda.get_device_name()
                if not model or model == "CUDA":
                    raise ValueError("cannot identify the active CUDA device")
                runtime["cuda_model"] = model
        except (ValueError, RuntimeError) as exc:
            raise pytest.UsageError(f"cannot select smoke device: {exc}") from exc
    pathlib.Path(os.environ["TV_RUNTIME_REPORT"]).write_text(json.dumps(runtime), encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", default="smoke")
    parser.add_argument("--device", default=os.environ.get("JITTOR_DEVICE", "cpu"))
    parser.add_argument("--evidence", type=pathlib.Path, required=True,
                        help="output path outside the repository")
    parser.add_argument("--hardware", default=os.environ.get("JITTOR_HARDWARE", ""),
                        help="measured chip model, not a vendor family")
    parser.add_argument("--pytest-arg", action="append", default=[])
    args = parser.parse_args(argv)
    if any(arg.split("=", 1)[0] in ("--junitxml", "--junit-xml") for arg in args.pytest_arg):
        parser.error("the suite runner manages JUnit output, remove the pytest redirect")
    lock = json.loads((ROOT / "upstream" / "lock.json").read_text(encoding="utf-8"))
    framework = json.loads((ROOT / "compatibility.json").read_text(encoding="utf-8"))["framework_source"]
    suite_document = json.loads((ROOT / "support" / "upstream-suites.json").read_text(encoding="utf-8"))
    suites = suite_document["suites"]
    not_applicable_map = suite_document.get("not_applicable", {})
    if args.suite not in suites:
        parser.error("unknown suite: " + args.suite)
    platform_skips = suite_document.get("run_platform_skips", [])
    tools = str(pathlib.Path(__file__).resolve().parent)
    run_env = dict(os.environ)
    smoke_device = args.device if args.suite == "smoke" and args.device in ("cpu", "cuda") else ""
    run_env["TV_SMOKE_DEVICE"] = smoke_device
    if smoke_device != "cuda":
        probed, probe_output = measured_hardware(args.device)
        if args.hardware and probed and args.hardware != probed:
            parser.error("--hardware %r differs from the measured %r" % (args.hardware, probed))
        if not (args.hardware or probed):
            parser.error("no hardware identity: pass --hardware or make the hardware probe available")
    run_env["PYTHONPATH"] = tools + (os.pathsep + run_env["PYTHONPATH"] if run_env.get("PYTHONPATH") else "")
    platform_args = []
    if platform_skips:
        run_env["JITTOR_RUN_PLATFORM_SKIPS"] = "\n".join(platform_skips)
        platform_args = ["-p", "platform_skips"]
    snapshot = ROOT / "upstream" / "snapshot"
    selected = list(suites[args.suite])
    for rel in selected:
        if not (snapshot / rel.split("::", 1)[0]).is_file():
            parser.error("missing snapshot file: " + rel)
    nodes = []
    failed_nodes = []
    skipped_nodes = []
    not_applicable_nodes = []
    counts = {"collected": 0, "passed": 0, "failed": 0, "skipped": 0, "errors": 0,
              "not_applicable_count": 0}
    # Keep both reports private to this invocation until they have been read.
    args.evidence.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.evidence.parent.absolute()) as directory:
        runtime_report = pathlib.Path(directory) / "runtime.json"
        report = pathlib.Path(directory) / "junit.xml"
        run_env["TV_RUNTIME_REPORT"] = str(runtime_report)
        command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                   "-p", "run_upstream_tests", "--junitxml", str(report),
                   *args.pytest_arg, *platform_args, *selected]
        code = subprocess.call(command, cwd=snapshot, env=run_env)
        if not runtime_report.is_file():
            parser.error("pytest did not verify the runtime, evidence unchanged")
        runtime = json.loads(runtime_report.read_bytes())
        if smoke_device == "cuda":
            probed = probe_output = runtime.pop("cuda_model")
            if args.hardware and args.hardware != probed:
                parser.error("--hardware %r differs from the measured %r" % (args.hardware, probed))
        try:
            results = ET.parse(report)
        except (OSError, ET.ParseError) as exc:
            parser.error(f"missing or invalid JUnit report, evidence unchanged: {exc}")
        for case in results.iter("testcase"):
            label = "%s::%s" % (case.get("classname", ""), case.get("name", ""))
            tags = {child.tag for child in case}
            excluded = None
            if tags & {"failure", "error", "skipped"}:
                excluded = next((reason for key, reason in not_applicable_map.items()
                                 if key in label), None)
            if excluded is not None:
                not_applicable_nodes.append({"node": label, "reason": excluded})
                counts["not_applicable_count"] += 1
                continue
            nodes.append(label)
            counts["collected"] += 1
            if "failure" in tags:
                counts["failed"] += 1
                failed_nodes.append(label)
            elif "error" in tags:
                counts["errors"] += 1
                failed_nodes.append(label)
            elif "skipped" in tags:
                counts["skipped"] += 1
                skipped_nodes.append(label)
            else:
                counts["passed"] += 1
        report.replace(args.evidence.with_suffix(args.evidence.suffix + ".junit.xml"))
    evidence = {
        "schema_version": 1,
        "backend": "jittor",
        "device": args.device,
        "hardware": args.hardware or probed,
        "hardware_source": "probe" if probed else "argument",
        "hardware_probe": probe_output,
        **runtime,
        "framework_repository": framework.get("repository"),
        "integration_branch": framework.get("integration_branch"),
        "suite": args.suite,
        "suites": {args.suite: suites[args.suite]},
        "command": command,
        "exit_code": code,
        "nodes": nodes,
        "failed_nodes": failed_nodes,
        "skipped_nodes": skipped_nodes,
        "not_applicable": not_applicable_nodes,
        "platform_skip_override": platform_skips,
        "upstream_commit": lock["commit"],
        "upstream_version": lock["version"],
        "recorded_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        **counts,
    }
    args.evidence.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    error_label = "error" if counts["errors"] == 1 else "errors"
    print(f"exit {code}, {counts['collected']} collected, {counts['passed']} passed, "
          f"{counts['failed']} failed, {counts['errors']} {error_label}, {counts['skipped']} skipped")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
