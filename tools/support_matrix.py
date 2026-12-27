#!/usr/bin/env python3
"""Render the support and validation pages, and import reviewed evidence.

Sources: `support/scope.json` (cases and per-backend status), `support/tasks.json`
(official upstream example per task), `support/upstream-suites.json` (selected
official test suites), `support/results.json` (host runs, suite runs and case
evidence) and `upstream/lock.json` (source pin, example inventory and snapshot
hashes).

`--check` fails when the pages or the snapshot are stale. `--record-suite` imports
one run written by `tools/run_upstream_tests.py`; `--record` imports one run and
binds it to a case.
"""

import argparse
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
DEVICES = ("cpu", "cuda", "rocm", "ascend")
PASS_STATUSES = ("bounded_pass", "historical_pass")
STATUSES = (*PASS_STATUSES, "unverified", "partial", "blocked", "not_applicable")
COLUMNS = ("CPU", "NVIDIA / CUDA", "AMD / ROCm", "Ascend")

LABELS = {
    "zh": {
        "support": "功能与芯片支持",
        "validation": "验证记录",
        "tasks": "项目",
        "unit": "上游单测",
        "device": "设备",
        "result": "结果",
        "scope": "验证范围与限制",
        "unverified": "未验证",
        "bounded_pass": "通过",
        "historical_pass": "通过（历史记录）",
        "unrecorded": "未记录",
        "partial": "部分验证",
        "blocked": "阻塞",
        "not_applicable": "不适用",
        "intro": "先列出上游单测，再列出官方任务。有通过记录的任务排在前面，其次是部分验证的任务。任务名链接到固定提交的上游示例，设备状态链接到验证记录。当前和历史任务通过记录的设备与上游路径须匹配对应任务。选定测试记录和官方示例记录不能共用同一个运行 ID。新记录须注明实际使用的设备数。套件运行器在收集测试前核对 Jittor 和 compat 来源，只从本次 pytest 生成的 JUnit 报告读取节点。当前套件记录的 `backend` 必须为 `jittor`，套件名和测试路径须与 `support/upstream-suites.json` 一致。",
        "baseline": "当前集成固定使用 [%s %s](%s/tree/%s) 和 [Jittor %s](%s/tree/%s)。",
        "legend": "通过指记录中的选定范围已通过。当前任务通过记录须与固定的 torchvision 和 Jittor 提交一致。历史通过仅适用于当时的运行。部分验证表示覆盖不完整或套件未通过。套件记录的 `nodes` 须为非空列表，每个测试 ID 都须是非空白字符串。套件通过要求至少执行一个适用节点，pytest 退出码为 0，且适用节点无失败、错误或跳过。当前和历史任务通过所引用的官方测试记录也必须满足这些条件，且 `backend` 必须为 `jittor`。阻塞表示当前条件下无法完成验收。未验证表示尚无验收结论。不适用表示该项不在此设备的验收范围内。",
        "testing": "验收与复现方法",
        "selected_nodes": "%d 个选定测试节点",
        "example_run": "官方示例记录",
        "official_run": "选定测试记录",
        "val_intro": "章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。",
        "host": "已记录 host：%d 项通过、%d 项跳过（`python tools/run_host_tests.py`）。主机契约覆盖 pin、任务范围、任务运行 ID 唯一性、证据中的源码提交、设备与示例路径、上游快照、套件与官方测试记录的后端、测试选择与节点 ID、来源检查与打包。设备支持需另行实测。",
        "all_unverified": "全部配置未验证",
        "no_config": "尚未登记配置",
        "example": "上游示例",
        "entry": "入口",
        "evidence": "运行记录见 [support/results.json](../support/results.json) 中的 `%s`（torchvision %s，Jittor 提交%s，设备数 %s）。",
        "suites": "官方套件",
        "suite_line": "- `%s` · %s · 采集 %d、通过 %d、失败 %d、错误 %d、跳过 %d，pytest 退出码 %s，硬件 %s，设备数 %s，torchvision `%s`，Jittor `%s`",
        "suite_fail": "  失败节点：%s",
        "no_suite": "尚无官方套件记录",
        "runtime_patch": "  运行时：`%s`（固定的 2.0.2 构建加上所列提交的兼容修复）",
        "na_line": "  不适用：%s — %s",
        "platform_skip_line": "  已显式运行平台 skip：%s（官方断言原样执行）",
    },
    "en": {
        "support": "Feature and hardware support",
        "validation": "Validation",
        "tasks": "Item",
        "unit": "Upstream unit tests",
        "device": "Device",
        "result": "Result",
        "scope": "Scope and limitations",
        "unverified": "Unverified",
        "bounded_pass": "Passed",
        "historical_pass": "Passed (historical)",
        "unrecorded": "unrecorded",
        "partial": "Partially verified",
        "blocked": "Blocked",
        "not_applicable": "Not applicable",
        "intro": "Upstream unit tests come first, followed by official tasks. Tasks with a passing record appear first, followed by partially verified tasks. Task names link to examples at the pinned upstream commit. Device statuses link to validation details. Evidence for current and historical task passes must match the claimed device and upstream example. Selected test runs and official example runs must use distinct run IDs. New task records must give the number of devices used. The suite runner verifies Jittor and compat sources before collection and reads nodes only from the JUnit report produced by that pytest run. Current suite records require `jittor` as the `backend`. Suite names and test paths must match `support/upstream-suites.json`.",
        "baseline": "This integration pins [%s %s](%s/tree/%s) and [Jittor %s](%s/tree/%s).",
        "legend": "Passed applies to the recorded scope. Current task passes require the pinned torchvision and Jittor commits. Historical passes apply only to the original runs. Partially verified indicates incomplete coverage or an unsuccessful suite run. Suite records require a nonempty list of test IDs in `nodes`, each a nonblank string. A suite passes when pytest runs at least one applicable test, exits with code 0 and reports no failures, errors or skips among applicable tests. Official tests cited for current and historical task passes must meet the same conditions and specify `jittor` as the `backend`. Blocked means validation could not finish under the current conditions. Unverified means no validation conclusion is recorded. Not applicable means the item is outside the validation scope for that device.",
        "testing": "Acceptance and reproduction",
        "selected_nodes": "Selected test nodes (%d)",
        "example_run": "Official example run",
        "official_run": "Selected test run",
        "val_intro": "Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.",
        "host": "Recorded host: %d passed, %d skipped (`python tools/run_host_tests.py`). Host checks cover pins, task scope, unique task run IDs, source commits, devices and example paths in evidence, the upstream snapshot, backends for suites and official task tests, test selections and node IDs, provenance and packaging. Device support requires a separate run.",
        "all_unverified": "All configurations unverified",
        "no_config": "No configuration registered",
        "example": "Upstream example",
        "entry": "Entry",
        "evidence": "See `%s` in [support/results.json](../support/results.json) (torchvision %s, Jittor commit %s, device count %s).",
        "suites": "Official suites",
        "suite_line": "- `%s` · %s · %d collected, %d passed, %d failed, %d errors, %d skipped, pytest exit code %s on %s, device count %s, torchvision `%s`, Jittor `%s`",
        "suite_fail": "  failing nodes: %s",
        "no_suite": "No official suite recorded yet",
        "runtime_patch": "  runtime: `%s` (the pinned 2.0.2 build plus the listed compatibility fixes)",
        "na_line": "  not applicable: %s - %s",
        "platform_skip_line": "  platform skip executed: %s (official assertions unchanged)",
    },
}


def load():
    read = lambda name: json.loads((ROOT / name).read_text(encoding="utf-8"))
    return (read("support/scope.json"), read("support/tasks.json"), read("support/results.json"),
            read("upstream/lock.json"), read("compatibility.json"),
            read("support/upstream-suites.json"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def suite_records(results, device, group="suites"):
    return [record for record in results.get(group, {}).values() if record.get("device") == device]


def valid_nodes(nodes):
    return isinstance(nodes, list) and bool(nodes) and all(
        isinstance(node, str) and node.strip() for node in nodes)


def suite_ok(record):
    return (record.get("exit_code") == 0 and not record.get("errors")
            and not record.get("failed") and not record.get("skipped") and valid_nodes(record.get("nodes"))
            and all(entry.get("reason") for entry in record.get("not_applicable", [])))


def suite_summary(results, device, words, validation=None):
    """Group current nodes together, keeping each archived run separate."""
    records = suite_records(results, device)
    groups = []
    if records:
        status = "bounded_pass" if all(suite_ok(record) for record in records) else "partial"
        groups.append((status, records))
    for record in suite_records(results, device, "historical_suites"):
        groups.append(("historical_pass", [record]))
    cells = []
    for status, runs in groups or [("unverified", [])]:
        cell = words[status]
        if validation:
            cell = "[%s](%s#unit-tests)" % (cell, validation)
        if runs:
            cell += " · Jittor `%s`" % runs[0]["framework_commit"][:12]
        if validation:
            nodes = {node for run in runs for node in run.get("nodes", [])}
            if nodes:
                cell += "<br>" + words["selected_nodes"] % len(nodes)
        cells.append(cell)
    return "<br>".join(cells)


def task_run(results, run_id):
    return (results.get("official_runs", {}).get(run_id)
            or results.get("example_runs", {}).get(run_id))


def check_framework(record, compat, run_id):
    if record.get("framework_commit") != compat["framework_source"]["commit"]:
        raise ValueError("missing or mismatched framework_commit for " + run_id)


def check_task_revisions(record, lock, compat, run_id):
    if record.get("upstream_commit") != lock["commit"]:
        raise ValueError("missing or mismatched upstream_commit for " + run_id)
    check_framework(record, compat, run_id)


def check_device_count(record, run_id):
    count = record.get("device_count")
    if type(count) is not int or count < 1:
        raise ValueError("device_count must be a positive integer for " + run_id)


def task_entry_matches(entry, example, lock):
    if entry == example:
        return True
    if not isinstance(entry, str) or lock["examples"].get(example) != "dir":
        return False
    # Compare upstream path components without resolving them on the host.
    return (entry.startswith(example + "/") and "\\" not in entry
            and all(part not in ("", ".", "..") for part in entry.split("/")))


def check_task_identity(record, case, device, lock, *, official):
    claim = case["id"] + "/" + device
    if record.get("device") != device:
        raise ValueError("evidence device differs from the claim: " + claim)
    example = case["example"]
    if (not official or "upstream_path" in record) and record.get("upstream_path") != example:
        raise ValueError("evidence belongs to another upstream path: " + claim)
    if not official:
        return
    # Official task runs identify the entry point in suite, e.g. references/depth/stereo/train.py.
    suite = record.get("suite")
    if not task_entry_matches(suite, example, lock):
        raise ValueError("official task needs a matching upstream path: " + claim)
    if "suites" in record and (not isinstance(record["suites"], dict) or set(record["suites"]) != {suite}):
        raise ValueError("official task suites differ from the upstream path: " + claim)


def check_official_task_evidence(record, run_id):
    if record.get("backend") != "jittor":
        raise ValueError("official task evidence backend must be jittor: " + run_id)
    for field in ("failed", "errors", "skipped"):
        if record.get(field):
            raise ValueError(f"official task evidence has {field}={record[field]}: {run_id}")
    if not valid_nodes(record.get("nodes")):
        raise ValueError("official task nodes must be a nonempty list of nonblank strings: " + run_id)


def check_current_suite(record, compat, suites, run_id):
    if record.get("backend") != "jittor":
        raise ValueError("suite backend must be jittor: " + run_id)
    if not valid_nodes(record.get("nodes")):
        raise ValueError("suite nodes must be a nonempty list of nonblank strings: " + run_id)
    check_framework(record, compat, run_id)
    name = record.get("suite")
    declared = suites["suites"]
    if not isinstance(name, str) or name not in declared:
        raise ValueError("unknown suite: " + str(name))
    if run_id != name + ":" + record["device"]:
        raise ValueError("suite record key differs from suite or device: " + run_id)
    if record.get("suites") != {name: declared[name]}:
        raise ValueError("suite selection differs from support/upstream-suites.json: " + run_id)


def check(scope, tasks, results, lock, compat, suites):
    if compat["upstream"]["commit"] != lock["commit"]:
        raise ValueError("compatibility.json and upstream/lock.json disagree on the commit")
    if compat["upstream"]["version"] != lock["version"]:
        raise ValueError("compatibility.json and upstream/lock.json disagree on the version")
    snapshot = ROOT / lock.get("snapshot_root", "upstream/snapshot")
    if set(tasks) != set(lock.get("examples", {})):
        raise ValueError("support/tasks.json must map exactly the upstream examples in upstream/lock.json")
    for rel, expected in lock.get("files", {}).items():
        path = snapshot / rel
        if not path.is_file():
            raise ValueError("missing snapshot file: " + rel)
        if digest(path) != expected:
            raise ValueError("snapshot file differs from the lock: " + rel)
    licence = lock.get("license") or {}
    if licence:
        path = snapshot / licence["path"]
        if not path.is_file() or digest(path) != licence["sha256"]:
            raise ValueError("snapshot licence differs from the lock")
    for name, paths in suites.get("suites", {}).items():
        if not paths:
            raise ValueError("empty official suite: " + name)
        for rel in paths:
            if not (snapshot / rel.split("::", 1)[0]).is_file():
                raise ValueError("suite " + name + " names a file outside the snapshot: " + rel)
    for group in ("suites", "historical_suites"):
        for run_id, record in results.get(group, {}).items():
            if "device_count" in record:
                check_device_count(record, run_id)
            if record.get("device") not in DEVICES:
                raise ValueError("suite record has an invalid device: " + run_id)
            if record.get("upstream_commit") != lock["commit"]:
                raise ValueError("suite record used a different upstream commit: " + run_id)
            if not record.get("hardware"):
                raise ValueError("suite record has no hardware identity: " + run_id)
            if group == "suites":
                check_current_suite(record, compat, suites, run_id)
                continue
            commit = record.get("framework_commit")
            if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
                raise ValueError("historical suite needs a full framework_commit: " + run_id)
            if record.get("backend") != "jittor" or not suite_ok(record):
                raise ValueError("historical suite needs a successful Jittor run: " + run_id)
    shared_ids = results.get("official_runs", {}).keys() & results.get("example_runs", {}).keys()
    if shared_ids:
        raise ValueError(f"duplicate task run ID: {min(shared_ids)} in both official_runs and example_runs")
    for group in ("official_runs", "example_runs"):
        for run_id, record in results.get(group, {}).items():
            # Only legacy IDs without a framework suffix predate device counts.
            if "@" in run_id or "device_count" in record:
                check_device_count(record, run_id)
    by_id = {}
    for case in scope["cases"] + scope.get("upstream_features", []):
        if case["id"] in by_id:
            raise ValueError("duplicate case " + case["id"])
        by_id[case["id"]] = case
        if set(case["backends"]) != set(DEVICES):
            raise ValueError("case " + case["id"] + " must list every backend")
        for device, claim in case["backends"].items():
            if claim["status"] not in STATUSES:
                raise ValueError("invalid status in " + case["id"] + "/" + device)
            if claim["status"] in (*PASS_STATUSES, "partial", "blocked") and not claim.get("scope"):
                raise ValueError("case " + case["id"] + "/" + device + " needs a recorded scope")
            if claim["status"] in PASS_STATUSES:
                run_id = claim.get("run_id")
                record = task_run(results, run_id)
                if not record or record.get("exit_code") != 0:
                    raise ValueError("pass needs a successful evidence record: " + case["id"] + "/" + device)
                official = run_id in results.get("official_runs", {})
                check_task_identity(record, case, device, lock, official=official)
                if official:
                    check_official_task_evidence(record, run_id)
                if claim["status"] == "bounded_pass":
                    check_task_revisions(record, lock, compat, run_id)
    if set(tasks) != {case.get("example") for case in by_id.values()}:
        raise ValueError("every case needs exactly one upstream example and vice versa")
    for path, title in tasks.items():
        if not title.get("zh") or not title.get("en"):
            raise ValueError("task needs both languages: " + path)
    return by_id


def record_suite(path, device, hardware, results, lock, compat, suites):
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("device") != device:
        raise ValueError("evidence device differs from the claim")
    if data.get("upstream_commit") != lock["commit"]:
        raise ValueError("evidence used a different upstream commit")
    if hardware and hardware != data.get("hardware"):
        raise ValueError("--hardware must equal the measured identity")
    if not data.get("hardware"):
        raise ValueError("evidence records no hardware identity")
    run_id = str(data.get("suite")) + ":" + device
    check_current_suite(data, compat, suites, run_id)
    runs = results.setdefault("suites", {})
    if run_id in runs:
        check_framework(runs[run_id], compat, run_id)
    runs[run_id] = data
    return True


def save_task_run(case, device, results, group, data, lock, compat, description):
    prefix = "example:" if group == "example_runs" else ""
    run_id = prefix + case["id"] + ":" + device
    check_task_revisions(data, lock, compat, run_id)
    check_device_count(data, run_id)
    status = case["backends"][device]["status"]
    if status not in ("unverified", "partial", "historical_pass"):
        raise ValueError("cannot upgrade a claim with status " + status)
    # Keep earlier revisions available under their original IDs.
    run_id += "@" + data["framework_commit"]
    if task_run(results, run_id) is not None:
        raise ValueError("task run already recorded: " + run_id)
    results.setdefault(group, {})[run_id] = data
    case["backends"][device] = {"status": "bounded_pass", "run_id": run_id,
                                "hardware": data["hardware"], "scope": description}
    return True


def record_case(path, case_id, device, hardware, scope, results, lock, compat):
    data = json.loads(path.read_text(encoding="utf-8"))
    case = next(c for c in scope["cases"] if c["id"] == case_id)
    check_task_identity(data, case, device, lock, official=True)
    if data.get("exit_code") != 0:
        raise ValueError("task pass requires exit code 0")
    check_official_task_evidence(data, case_id + ":" + device)
    measured = data.get("hardware") or ""
    if hardware and hardware != measured:
        raise ValueError("--hardware must equal the measured identity")
    if not measured:
        raise ValueError("evidence records no hardware identity")
    description = "official suite " + data["suite"]
    return save_task_run(case, device, results, "official_runs", data, lock, compat, description)


def record_example(path, case_id, device, hardware, scope, results, lock, compat):
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("kind") != "example":
        raise ValueError("example evidence must have kind example")
    case = next(c for c in scope["cases"] if c["id"] == case_id)
    check_task_identity(data, case, device, lock, official=False)
    if data.get("exit_code") != 0:
        raise ValueError("example evidence did not complete successfully")
    measured = data.get("hardware") or ""
    if hardware and hardware != measured:
        raise ValueError("--hardware must equal the measured identity")
    if not measured:
        raise ValueError("example evidence records no hardware identity")
    return save_task_run(case, device, results, "example_runs", data, lock, compat,
                         data.get("scope") or "official example executed")


def link(lock, path):
    kind = lock["examples"][path]
    return "%s/%s/%s/%s" % (lock["repository"], "tree" if kind == "dir" else "blob",
                            lock["commit"], path)


def device_label(device):
    return {"cpu": "CPU", "cuda": "NVIDIA / CUDA", "rocm": "AMD / ROCm", "ascend": "Ascend"}[device]


def ordered_cases(scope, tasks):
    by_example = {case["example"]: case for case in scope["cases"]}

    def priority(path):
        statuses = {claim["status"] for claim in by_example[path]["backends"].values()}
        if statuses.intersection(PASS_STATUSES):
            return 0
        if "partial" in statuses:
            return 1
        return 2

    return [by_example[path] for path in sorted(tasks, key=priority)]


def support_page(scope, tasks, results, lock, compat, suites, language):
    words = LABELS[language]
    suffix = "" if language == "zh" else ".en"
    validation = "validation" + suffix + ".md"
    testing = "testing" + suffix + ".md"
    upstream = compat["upstream"]
    framework = compat["framework_source"]
    baseline = words["baseline"] % (upstream["package"], upstream["version"], upstream["repository"],
                                     upstream["commit"], framework["version"], framework["repository"],
                                     framework["commit"])
    lines = ["# " + words["support"], "", "[中文](support.md) · [English](support.en.md)", "",
             words["intro"], "", baseline, "",
             "[%s](%s) · [%s](%s)" % (words["validation"], validation, words["testing"], testing), "",
             "| " + words["tasks"] + " | " + " | ".join(COLUMNS) + " |",
             "| --- | --- | --- | --- | --- |"]

    cells = [suite_summary(results, device, words, validation) for device in DEVICES]
    lines.append("| [%s](%s) | %s |" % (words["unit"], testing, " | ".join(cells)))

    for case in ordered_cases(scope, tasks):
        path = case["example"]
        title = tasks[path][language]
        cells = []
        for device in DEVICES:
            claim = case["backends"][device]
            cell = "[%s](%s#%s)" % (words[claim["status"]], validation, case["id"])
            run_id = claim.get("run_id")
            if run_id in results.get("example_runs", {}):
                cell += "<br>" + words["example_run"]
            elif run_id in results.get("official_runs", {}):
                cell += "<br>" + words["official_run"]
            cells.append(cell)
        lines.append("| [%s](%s) | %s |" % (title, link(lock, path), " | ".join(cells)))
    lines += ["", words["legend"]]
    return "\n".join(lines) + "\n"


def validation_page(scope, tasks, results, lock, compat, suites, language):
    words = LABELS[language]
    host = results.get("host", {})
    suffix = "" if language == "zh" else ".en"
    support = "support" + suffix + ".md"
    testing = "testing" + suffix + ".md"
    lines = ["# " + words["validation"], "", "[中文](validation.md) · [English](validation.en.md)", "",
             words["val_intro"], "",
             "[%s](%s) · [%s](%s)" % (words["support"], support, words["testing"], testing), "",
             '<a id="unit-tests"></a>', "", "## " + words["unit"], "",
             words["host"] % (host.get("passed", 0), host.get("skipped", 0)), "",
             "| " + words["device"] + " | " + words["result"] + " |", "| --- | --- |"]
    for device in DEVICES:
        lines.append("| %s | %s |" % (device_label(device), suite_summary(results, device, words)))
    for device in DEVICES:
        runs = [("bounded_pass" if suite_ok(run) else "partial", run)
                for run in suite_records(results, device)]
        runs.extend(("historical_pass", run) for run in suite_records(results, device, "historical_suites"))
        if not runs:
            continue
        lines += ["", "**" + words["suites"] + " / " + device_label(device) + "**", ""]
        for status, record in runs:
            lines.append(words["suite_line"] % (record.get("suite"), words[status], record.get("collected", 0),
                                                record.get("passed", 0), record.get("failed", 0),
                                                record.get("errors", 0), record.get("skipped", 0),
                                                record.get("exit_code", "—"),
                                                "%s%s" % (record.get("hardware"), " (" + str(record["hardware_source"]) + ")" if record.get("hardware_source") else ""),
                                                record.get("device_count", words["unrecorded"]),
                                                record["upstream_commit"][:12], record["framework_commit"]))
            if record.get("runtime_patch"):
                lines.append(words["runtime_patch"] % record["runtime_patch"])
            if record.get("platform_skip_override"):
                lines.append(words["platform_skip_line"] % "; ".join(record["platform_skip_override"]))
            for entry in record.get("not_applicable", []):
                reason = entry.get("reason")
                if isinstance(reason, dict):
                    reason = reason.get(language, reason.get("en"))
                lines.append(words["na_line"] % (entry.get("node"), reason))
            if record.get("failed") or record.get("errors"):
                lines.append(words["suite_fail"] % (", ".join(record.get("failed_nodes", [])[:5]) or "-"))
    for case in ordered_cases(scope, tasks):
        path = case["example"]
        title = tasks[path][language]
        lines += ["", '<a id="%s"></a>' % case["id"], "", "## " + title, "",
                  "%s: [`%s`](%s)" % (words["example"], path, link(lock, path))]
        if case.get("entry"):
            lines += ["", "%s: `%s`" % (words["entry"], case["entry"])]
        lines += ["",
                  "| " + words["device"] + " | " + words["result"] + " | " + words["scope"] + " |",
                  "| --- | --- | --- |"]
        evidence_ids = []
        for device in DEVICES:
            claim = case["backends"][device]
            state = words[claim["status"]]
            scope_text = claim.get("scope")
            if isinstance(scope_text, dict):
                scope_text = scope_text[language]
            uncovered = scope_text or (words["all_unverified"] if claim["status"] == "unverified"
                                       else words["no_config"])
            lines.append("| %s | %s | %s |" % (device_label(device), state, uncovered))
            if claim.get("run_id"):
                evidence_ids.append(claim["run_id"])
        for run_id in evidence_ids:
            record = task_run(results, run_id) or {}
            upstream = record.get("upstream_commit")
            framework = record.get("framework_commit")
            count = record.get("device_count", words["unrecorded"])
            lines += ["", words["evidence"] % (
                run_id, f"`{upstream}`" if upstream else words["unrecorded"],
                f"`{framework}`" if framework else words["unrecorded"], count)]
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--record-suite", type=pathlib.Path, help="import one completed suite run")
    parser.add_argument("--record", type=pathlib.Path, help="import one completed run for a case")
    parser.add_argument("--record-example", type=pathlib.Path, help="import one completed official example run")
    parser.add_argument("--case")
    parser.add_argument("--device", choices=DEVICES)
    parser.add_argument("--hardware")
    args = parser.parse_args(argv)
    scope, tasks, results, lock, compat, suites = load()
    changed = False
    if args.record_suite:
        if not args.device:
            parser.error("--record-suite needs --device")
        changed = record_suite(args.record_suite, args.device, args.hardware, results, lock, compat, suites)
    if args.record:
        if not (args.case and args.device):
            parser.error("--record needs --case and --device")
        changed = record_case(args.record, args.case, args.device, args.hardware,
                              scope, results, lock, compat) or changed
    if args.record_example:
        if not (args.case and args.device):
            parser.error("--record-example needs --case and --device")
        changed = record_example(args.record_example, args.case, args.device, args.hardware,
                                 scope, results, lock, compat) or changed
    check(scope, tasks, results, lock, compat, suites)
    pages = {}
    for language in ("zh", "en"):
        suffix = "" if language == "zh" else ".en"
        pages[ROOT / "docs" / ("support" + suffix + ".md")] = support_page(
            scope, tasks, results, lock, compat, suites, language)
        pages[ROOT / "docs" / ("validation" + suffix + ".md")] = validation_page(
            scope, tasks, results, lock, compat, suites, language)
    if changed:
        (ROOT / "support" / "scope.json").write_text(
            json.dumps(scope, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (ROOT / "support" / "results.json").write_text(
            json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    failed = False
    for path, text in pages.items():
        if args.check and not changed:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                print("stale: " + str(path), file=sys.stderr)
                failed = True
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
