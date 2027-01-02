# Upstream guide

Upstream: https://github.com/pytorch/vision @ `4260301135e34180d865426765487113f84e7707` (version label `v0.29.2`).

- The official examples and tests live in the upstream checkout and are run the upstream
  way; this repository copies no example code;
- `upstream/lock.json` fixes the source and records the example inventory (path, kind
  and entry point); `support/tasks.json` is the task view of that inventory;
- `upstream/snapshot/` is a verbatim copy of the selected official tests and their
  licence, with each file's SHA-256 in `upstream/lock.json`;
- `support/upstream-suites.json` lists suite names and test paths in the snapshot.
  Pass one of those names to `tools/run_upstream_tests.py` with `--suite`.
- Failures are recorded as upstream defects here, never worked around.

## Check out the pinned source

The `v0.29.2` tag resolves to `f12281517f1b`. This integration uses the commit in
`upstream/lock.json` for its tests and examples. From the integration root, set
`VISION_DIR` to a new directory outside this repository, then fetch and verify that commit.

```bash
pin=$(python -c 'import json; print(json.load(open("upstream/lock.json"))["commit"])')
git init "$VISION_DIR" &&
git -C "$VISION_DIR" fetch --depth=1 git@github.com:pytorch/vision.git "$pin" &&
git -C "$VISION_DIR" switch --detach FETCH_HEAD &&
test "$(git -C "$VISION_DIR" rev-parse HEAD)" = "$pin"
```

## Verify the imported package

The shim can provide its own `torchvision`. Activate the Jittor environment in a
fresh shell. Set `VISION_DIR` to the absolute path of the verified checkout and
`STATE` to the absolute path of a writable directory reserved for this environment
outside both repositories. The commands below put the checkout first and check
which file Python loads after importing `torch`.

```bash
export JITTOR_TORCH_SHIM=1
export JITTOR_TORCH_RUNTIME_ROOT="${STATE:?}/tv-shim"
mkdir -p "$JITTOR_TORCH_RUNTIME_ROOT/site-packages"
export PYTHONPATH="${VISION_DIR:?}:$JITTOR_TORCH_RUNTIME_ROOT/site-packages"
python - "$VISION_DIR" <<'PY'
import sys
from pathlib import Path
import torch
import torchvision

expected = Path(sys.argv[1], "torchvision", "__init__.py").resolve()
loaded = Path(torchvision.__file__).resolve()
if loaded != expected:
    raise SystemExit(f"Expected {expected}, loaded {loaded}")
print(loaded)
PY
```

Continue in the same shell only if the check succeeds. If it fails, resolve the
import error or path mismatch before collecting evidence. Keep the native PyTorch
environment separate from these exports.

At this Jittor commit, the suite report may read `versions.torchvision` from the
shim’s distribution metadata (`0.26.0`). Check the file path above and the checkout
commit to identify the code that ran.
For MaxViT smoke, select `--device cpu` or `--device cuda` explicitly.

Run the [suite](testing.en.md) in this environment. The runner checks both framework
sources and manages the JUnit output path. Leave JUnit options out of `--pytest-arg`.
Both suite records and official tests cited for task passes require `jittor` as
the `backend`. The `device` field identifies the execution device (for example, `cpu`).
The `nodes` field must list at least one executed test ID. Each ID must be a nonblank string.
Even if pytest exits with code 0, a run cannot support a task pass if the JSON
reports a nonzero count for `failed`, `errors` or `skipped`.
Record suites and [example tasks](development.en.md) separately. Check each task’s
device and upstream example path. Verify the full Jittor commit from the checkout
or build record used for the run. Check the run logs for the
number of devices used and enter it as `device_count` in the task JSON.
Set `upstream_commit` in that JSON to the output of `git -C "$VISION_DIR" rev-parse HEAD` for this run.
When recording tasks, use distinct run IDs for official tests and standalone examples.
