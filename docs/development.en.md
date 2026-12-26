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
- [Verify the import path](upstream-guide.en.md) before collecting evidence.
  After a real run, update the case's device status and record the evidence in
  `support/results.json`.
- During the wheel build, `setup.py` copies the root `compatibility.json` into the
  package. Before publishing, run the host tests, build and package check in the
  [testing guide](testing.en.md).
