# Development

- No upstream code is modified or copied here: examples are registered as path plus entry
  point and run inside the upstream checkout.
- Change the pin in `compatibility.json`, `jittor_torchvision/pins.py` and `upstream/lock.json`
  together, or the host contract fails.
- When changing the framework source, update both dependency URLs in `pyproject.toml`
  using `framework_source.repository` and the full `commit`. Verify that the archive
  downloads and contains `jittor` at the root and `jittor-compat` in `compat/`.
- Adding a task means registering the upstream path in `upstream/lock.json` under
  `examples`, adding its title to `support/tasks.json` and a case with the same id to
  `support/scope.json`.
- During the wheel build, `setup.py` copies the root `compatibility.json` into the
  package. Before publishing, run the host tests, build and package check in the
  [testing guide](testing.en.md).

## Task evidence and framework upgrades

[Verify the import path](upstream-guide.en.md), run the pinned checkout with the
selected weights and record the full Jittor commit used and the device count.
Both `--record` and `--record-example` require `framework_commit` to match
`framework_source.commit` in `compatibility.json`. New run IDs include the commit
so earlier records remain in `support/results.json`.

Before changing the pin, rerun all previously passing tasks on available hardware.
For unavailable hardware, mark the task as `historical_pass` in `support/scope.json`
and keep its original `run_id` and scope. Never infer a missing commit.
Importing a successful rerun can move a historical pass directly to `bounded_pass`.
Regenerate both languages with `python tools/support_matrix.py`, then run
`python tools/support_matrix.py --check`.
