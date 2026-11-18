# Upstream guide

Upstream: https://github.com/pytorch/vision @ `4260301135e34180d865426765487113f84e7707` (v0.29.2).

- The official tests live in the upstream checkout (`tests/` or `test/`); run them the
  upstream way;
- No upstream snapshot is vendored here: `upstream/lock.json` fixes the source and
  `support/upstream-suites.json` records runnable selections; see `upstream/README.md`
  for why;
- Failures are recorded as upstream defects here, never worked around.
