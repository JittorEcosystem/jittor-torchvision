# 开发与维护

- 本仓不修改上游，也不复制上游示例：示例以路径 + 入口的形式登记，运行在上游 checkout 里。
- 改 pin 时同时改 `compatibility.json`、`jittor_torchvision/pins.py` 与 `upstream/lock.json`，
  否则主机契约失败。
- 更换框架来源时，同步更新 `pyproject.toml` 中两条依赖 URL，使用 `framework_source.repository`
  和完整的 `commit`。确认归档可下载，根目录包含 `jittor`，`compat/` 包含 `jittor-compat`。
- 新增任务 = 在 `upstream/lock.json` 的 `examples` 里登记上游路径，在
  `support/tasks.json` 写标题，并在 `support/scope.json` 加同 id 的 case。
- 采集证据前[核对导入来源](upstream-guide.md)。实际运行后，更新对应 case 的设备状态，并在 `support/results.json` 记录证据。
- 构建 wheel 时，`setup.py` 会将根目录的 `compatibility.json` 复制到包内。
  发布前按[测试指南](testing.md)运行主机测试、构建和打包检查。
