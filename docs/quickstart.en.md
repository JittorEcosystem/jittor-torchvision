# Quickstart

If you installed the integration wheel, inspect its declared versions from outside the checkout.

```bash
python -I -c 'import jittor_torchvision as tv; print(tv.compatibility())'
```

1. When installing the wheel, pip takes both `jittor` and `jittor-compat` (version `2.0.2`)
   from [uyzhang/jittor](https://github.com/uyzhang/jittor) at
   `f0e8625527aa39b62280ba936ada1c791ac2158d`. For [suite evidence](testing.en.md), install the
   integration wheel with dependencies in a clean environment so pip records both sources.
   Set `JITTOR_TORCH_SHIM=1` to enable `jittor.compat`.
2. Follow the [upstream guide](upstream-guide.en.md) to check out
   `4260301135e34180d865426765487113f84e7707` and verify that Python imports
   `torchvision` from that directory.
3. Confirm the integration with `python examples/minimal.py`, then run the official
   examples inside that checkout as their own documentation says (task list and entry
   points on the [support page](support.en.md));
4. Run the [upstream tests](upstream-guide.en.md) and keep the JSON and JUnit XML from the same run.
   For the MaxViT smoke tests, use separate [CPU and CUDA commands](testing.en.md) and report files.
   Before importing a suite, confirm that `backend` is `jittor` in the JSON and check the suite name
   and test paths against `support/upstream-suites.json`.
   Check that `nodes` is a nonempty list of test IDs, each a nonblank string.
   Keep suite runs separate from [task evidence](testing.en.md#task-pass-evidence).
   Use distinct task run IDs for official tests and standalone examples.
   Check each task’s device and upstream path. Verify that `upstream_commit`
   matches the commit from step 2. For official test runs, also
   check that `backend` is `jittor` and that `exit_code`, `failed`, `errors` and
   `skipped` are all zero.
   Follow the [development guide](development.en.md)
   to record the Jittor commit, environment and result. Set `device_count` in the task JSON
   to the number of devices used.

Why this repository exists: Transforms (resize, interpolate) and operators (NMS, roi_align) are the implicit surface everything above depends on.

Check each suite’s Jittor commit, error count and pytest exit code on the [validation page](validation.en.md).
Historical passes apply only to the original runs.
