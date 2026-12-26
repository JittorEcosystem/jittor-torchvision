# 上游指南

上游仓：https://github.com/pytorch/vision @ `4260301135e34180d865426765487113f84e7707`（版本标记 `v0.29.2`）。

- 官方示例与测试都在上游 checkout 内，按上游 README 的方式运行；本仓不复制示例代码；
- `upstream/lock.json` 固定来源并记录示例清单（路径、类型与入口），
  `support/tasks.json` 就是这份清单的任务视图；
- `upstream/snapshot/` 是选定官方测试与许可证的逐字快照，`upstream/lock.json` 记录每个文件的 SHA-256；
- `support/upstream-suites.json` 记录从快照选出的可执行套件；运行用 `tools/run_upstream_tests.py`；
- 任何失败都在本仓的记录里标成上游问题，不在本仓绕过。

## 检出锁定的源码

`v0.29.2` 标签指向 `f12281517f1b`。本仓的测试和示例使用 `upstream/lock.json`
中记录的提交。在本仓根目录下，将 `VISION_DIR` 设为仓库外的新目录路径，再获取并核对该提交。

```bash
pin=$(python -c 'import json; print(json.load(open("upstream/lock.json"))["commit"])')
git init "$VISION_DIR" &&
git -C "$VISION_DIR" fetch --depth=1 git@github.com:pytorch/vision.git "$pin" &&
git -C "$VISION_DIR" switch --detach FETCH_HEAD &&
test "$(git -C "$VISION_DIR" rev-parse HEAD)" = "$pin"
```
