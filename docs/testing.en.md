# Testing and validation

Before running `run_upstream_tests.py`, [verify the import path](upstream-guide.en.md)
in the test environment.

```bash
python tools/run_host_tests.py           # pins, task/scope model, upstream example inventory (pytest)
python -m build                          # build the sdist, then the wheel from the sdist
python tools/check_package.py            # check the artifacts in dist/
python tools/support_matrix.py --check   # check suite and task revisions, generated pages and snapshot
python tools/run_upstream_tests.py --suite smoke --evidence "$STATE/smoke.json"
```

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
