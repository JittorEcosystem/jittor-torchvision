# Upstream guide

Upstream: https://github.com/pytorch/vision @ `4260301135e34180d865426765487113f84e7707` (version label `v0.29.2`).

- The official examples and tests live in the upstream checkout and are run the upstream
  way; this repository copies no example code;
- `upstream/lock.json` fixes the source and records the example inventory (path, kind
  and entry point); `support/tasks.json` is the task view of that inventory;
- `upstream/snapshot/` is a verbatim copy of the selected official tests and their
  licence, with each file's SHA-256 in `upstream/lock.json`;
- `support/upstream-suites.json` records the runnable selections from that snapshot;
  run them with `tools/run_upstream_tests.py`;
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
