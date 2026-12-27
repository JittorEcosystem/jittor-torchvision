# 开发与维护

- 本仓不修改上游，也不复制上游示例：示例以路径 + 入口的形式登记，运行在上游 checkout 里。
- 改 pin 时同时改 `compatibility.json`、`jittor_torchvision/pins.py` 与 `upstream/lock.json`，
  否则主机契约失败。
- 更换框架来源时，同步更新 `pyproject.toml` 中两条依赖 URL，使用 `framework_source.repository`
  和完整的 `commit`。确认归档可下载，根目录包含 `jittor`，`compat/` 包含 `jittor-compat`。
- 新增任务 = 在 `upstream/lock.json` 的 `examples` 里登记上游路径，在
  `support/tasks.json` 写标题，并在 `support/scope.json` 加同 id 的 case。
- 构建 wheel 时，`setup.py` 会将根目录的 `compatibility.json` 复制到包内。
  发布前按[测试指南](testing.md)运行主机测试、构建和打包检查。

## 任务证据与框架升级

[核对导入来源](upstream-guide.md)后，在固定的上游源码和权重上实测，记录实际使用的
Jittor 完整提交和设备数。导入任务证据时，`--record` 和 `--record-example` 都要求
`framework_commit` 与 `compatibility.json` 的 `framework_source.commit` 一致。
新记录的 ID 含提交，旧记录保留在 `support/results.json`。

更换框架提交前，先复验本地可测的所有已通过任务。缺少相应硬件时，在
`support/scope.json` 中将对应任务标为 `historical_pass`，保留原 `run_id` 和验证范围。
旧记录缺少提交时不得推测补填。复验通过后可直接导入新记录，恢复为 `bounded_pass`。
运行 `python tools/support_matrix.py` 重新生成中英文页面，再执行 `python tools/support_matrix.py --check`。
