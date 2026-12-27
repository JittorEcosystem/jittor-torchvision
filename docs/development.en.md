# Development

- No upstream code is modified or copied here: examples are registered as path plus entry
  point and run inside the upstream checkout.
- Keep `compatibility.json` and `jittor_torchvision/pins.py` in sync. For a Jittor-only
  upgrade, verify and retain the torchvision commit, version and snapshot hashes
  in `upstream/lock.json`.
- When changing the framework source, update both dependency URLs in `pyproject.toml`
  using `framework_source.repository` and the full `commit`. Verify that the archive
  downloads and contains `jittor` at the root and `jittor-compat` in `compat/`.
- Adding a task means registering the upstream path in `upstream/lock.json` under
  `examples`, adding its title to `support/tasks.json` and a case with the same id to
  `support/scope.json`.
- During the wheel build, `setup.py` copies the root `compatibility.json` into the
  package. Before publishing, run the host tests, build and package check in the
  [testing guide](testing.en.md).

## Suite and task evidence across framework upgrades

[Verify the import path](upstream-guide.en.md), run the pinned checkout with the
selected weights and record the full Jittor commit used and the device count.
Both `--record` and `--record-example` require `framework_commit` to match
`framework_source.commit` in `compatibility.json` and `upstream_commit` to match
`commit` in `upstream/lock.json`. Both also require a positive integer
`device_count`. New task run IDs end in `@commit`. The `--check` command verifies counts on
all such records, even after a later run replaces them. Keep older entries without a suffix
in `support/results.json`. Missing counts display as “unrecorded”. Never infer them
from the hardware model or visible devices.

For MaxViT smoke, rerun each available device with its own `--device` and evidence path.

Before importing new suite evidence, review both entries in `framework_sources`
and the `framework_commit` written by the [runner](testing.en.md).
Check that `nodes` is a nonempty list and each ID is a nonblank string matching
the `.junit.xml` file from the same run. If the runner produced no new
evidence, do not import the previous JSON as a rerun. Keep older records intact
without backfilling sources.

Each current suite record needs a `<suite>:<device>` key and `jittor` as its `backend`.
When test paths change, rerun the affected suites. Keep historical selections as recorded.

Rerun all previously passing suites and tasks on available hardware with the new
framework commit. Verify that they still pass before merging the pin change.

Before importing a new suite, enter the measured `device_count` from the logs as a
positive integer in a copy of the report. Keep the original JSON and XML together.
Older suite records without a count show “unrecorded” on the validation page.

In `support/results.json`, move each earlier passing suite record unchanged from
`suites` to `historical_suites` under a unique `<suite>:<device>@<full old Jittor SHA>`
key. The pass and its commit stay visible even when the hardware is unavailable.
After reviewing a rerun, set `JITTOR_DEVICE` to the recorded `device` and run
`python tools/support_matrix.py --record-suite "$STATE/smoke.json" --device "$JITTOR_DEVICE"`.
The import requires a matching `framework_commit` and refuses to overwrite another
revision's record. After import, check the suite status on the [validation page](validation.en.md).
Runs with errors or a nonzero exit remain partially verified and cannot be archived as passes.

For unavailable hardware, mark the task as `historical_pass` in `support/scope.json`
and keep its original `run_id` and scope. Verify that the linked record matches the
device and [upstream example path](testing.en.md#task-pass-evidence), even when
several runs share a framework commit. For each linked official test run, verify that
`backend` is `jittor` and `nodes` lists at least one executed test. Check that pytest
exited with code 0 and applicable tests had no failures, errors or skips.
Never infer a missing commit.
Check all keys in `official_runs` and `example_runs` for IDs shared by both groups.
Importing a successful rerun can move a historical pass directly to `bounded_pass`.
Regenerate both languages with `python tools/support_matrix.py`, then run
`python tools/support_matrix.py --check`.
