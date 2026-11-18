# 上游指南

上游仓：https://github.com/pytorch/vision @ `4260301135e34180d865426765487113f84e7707`（v0.29.2）。

- 官方示例与测试都在上游 checkout 内，按上游 README 的方式运行；本仓不复制示例代码；
- `upstream/lock.json` 固定来源并记录示例清单（路径、类型与入口），
  `support/tasks.json` 就是这份清单的任务视图；
- `upstream/snapshot/` 是选定官方测试与许可证的逐字快照，`upstream/lock.json` 记录每个文件的 SHA-256；
- `support/upstream-suites.json` 记录从快照选出的可执行套件；运行用 `tools/run_upstream_tests.py`；
- 任何失败都在本仓的记录里标成上游问题，不在本仓绕过。
