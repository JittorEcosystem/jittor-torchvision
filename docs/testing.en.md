# Testing and validation

Before running `run_upstream_tests.py`, [verify the import path](upstream-guide.en.md)
in the test environment.

```bash
python tools/run_host_tests.py           # pins, task/scope model, upstream example inventory (pytest)
python -m build                          # build the sdist, then the wheel from the sdist
python tools/check_package.py            # check the artifacts in dist/
python tools/support_matrix.py --check   # check suite and task revisions, generated pages and snapshot
JT_USE_CUDA=0 JT_BACKEND_FALLBACK=error python tools/run_upstream_tests.py --suite smoke --device cpu --evidence "$STATE/smoke.json"
```

For a CUDA run, select one GPU in your environment and use a separate report.

```bash
JT_USE_CUDA=1 JT_BACKEND_FALLBACK=error python tools/run_upstream_tests.py --suite smoke --device cuda --evidence "$STATE/smoke-cuda.json"
```

The two MaxViT tests in `smoke` call `torch.randn` without specifying a device.
Before collection, the runner sets the CPU or CUDA default and checks the device
of a new tensor. A mismatch stops the run and preserves existing reports.
CPU runs use the model from `lscpu`. If unavailable, supply the measured CPU
model via `--hardware`. CUDA smoke runs query the active GPU inside pytest.
The `models` suite retains its own device selection.

## Suite runtime sources

Before collection, the pytest process checks the version and `direct_url.json` of
both `jittor` and `jittor-compat`. Both must come from the archive pinned by full
commit in `pyproject.toml`. Only the latter uses the `compat` subdirectory.
The runner checks framework files against the SHA-256 hashes in each installed
`RECORD`, verifies both package import paths and confirms that Jittor owns
`torch`. New evidence lists both sources under `framework_sources`.

Missing or mismatched sources stop the run and leave existing JSON intact.
Use pip to install the integration wheel with dependencies in a clean environment.
Local framework wheels and editable installs lack the required archive records
even when their versions match.

## Suite reports

The command above writes `smoke.json` and the matching `smoke.json.junit.xml`.
Each invocation collects runtime sources and XML in its own temporary directory.
The runner rejects `--junitxml` and `--junit-xml` passed through `--pytest-arg`.
If the new XML is missing or cannot be parsed, the runner reports an error and
leaves both previous files intact. It saves complete reports for diagnosis even
when pytest exits with a nonzero code.

The runner’s final line shows the pytest exit code and counts for applicable nodes.
Setup errors count toward `errors` in the JSON and appear separately from assertion
failures. This example shows one passing test and one setup error.

```text
exit 1, 2 collected, 1 passed, 0 failed, 1 error, 0 skipped
```

Both `--record-suite` and `--check` require `backend` to be `jittor` in every current
suite record, including partially verified runs. In both current and historical suite
records, `nodes` must be a nonempty list of test IDs, each a nonblank string.
Even for one test, use `["test"]`, not `"test"`.
In current records, `suite` must name a suite in `support/upstream-suites.json`. The `suites` mapping
must contain only that suite and its exact list of paths in the declared order.
For example, a `smoke` run selects `test/test_architecture_ops.py` and cannot
be recorded as `models`.

## Suite pass criteria

Each run needs at least one applicable node, pytest `exit_code` 0 and no failures,
errors or skips among applicable nodes. The runner lists `not_applicable` nodes
separately. Each exclusion needs a reason and leaves the pytest exit code unchanged.
A missing or nonzero exit code keeps the run partially verified even if every
applicable node passed. The support table shows Passed for a device only when all
its current suite records pass.

## Task pass evidence

Both `--record` and `--record-example` require a positive integer `device_count` in
the task JSON. Count distinct devices used for computation from the run logs.
If four cards were visible and two ran the task, use `"device_count": 2`.
The recorded `device` must match `--device`. Both imports and `--check` compare
the evidence with the task’s `example` in `support/scope.json`, including for
historical passes.

Both imports require the full torchvision commit used for the run in `upstream_commit`.
It must match `commit` in `upstream/lock.json`. Both `--check` and page generation
verify this for every `bounded_pass` task. For a `historical_pass`, the validation
page shows the original commit or “unrecorded” if missing.

- For `--record-example`, set `upstream_path` to the exact example path, such as
  `references/classification`.
- For `--record`, `suite` must name the example or an entry point inside its directory,
  such as `references/classification/train.py`. Use the repository-relative path
  without `.` or `..` components. If present, `suites` must have that path as its only
  key and `upstream_path` must match the example.
- Import unit test runs such as `smoke` with `--record-suite`. Keep the JSON and
  JUnit XML together. A suite run alone cannot establish a task pass.

For official task tests, `--record` requires `backend` to be `jittor` and `nodes` to
list at least one executed test ID. Each ID must be a nonblank string. The exit code
(`exit_code`) and the counts for `failed`, `errors` and `skipped` must all be zero.
`--check` applies the same rules to `official_runs` linked to current and historical
task passes. Standalone examples imported with `--record-example` do not require
`backend`, `nodes` or pytest counts.

In `support/results.json`, a task run ID cannot appear in both `official_runs` and
`example_runs`. Both `--check` and page generation report the duplicate ID and stop,
even when no task references it.

## Packaging and support status

The package check compares `compatibility.json` at the sdist root and inside the
wheel package byte for byte with the original at the repository root. It uses
`packaging` (installed with `build`) to parse `Requires-Dist` offline in both artifacts.
`jittor` and `jittor-compat` must each appear once and point to the repository and
commit in `framework_source`. Only `jittor-compat` uses `#subdirectory=compat`.
CI also installs the wheel with `--no-deps` outside the checkout and uses `python -I` to
check the full result of `jittor_torchvision.compatibility()`.

Host contracts cover pins, packaging, task scope and the upstream example inventory.
Device support requires a separate run. `--check` rejects current suite records and
`bounded_pass` tasks if `framework_commit` is missing or differs from the pin. The
support table counts current and historical nodes separately. “Passed (historical)”
on the [validation page](validation.en.md) applies only to the earlier run.
See the [development guide](development.en.md) for revalidation.
