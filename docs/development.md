# 开发与维护

- 本仓不修改上游，也不复制上游示例：示例以路径 + 入口的形式登记，运行在上游 checkout 里。
- 保持 `compatibility.json` 和 `jittor_torchvision/pins.py` 一致。仅更换 Jittor 提交时，
  核对 `upstream/lock.json` 中的 torchvision 提交、版本和快照摘要，保留原有锁定值。
- 更换框架来源时，同步更新 `pyproject.toml` 中两条依赖 URL，使用 `framework_source.repository`
  和完整的 `commit`。确认归档可下载，根目录包含 `jittor`，`compat/` 包含 `jittor-compat`。
- 新增任务 = 在 `upstream/lock.json` 的 `examples` 里登记上游路径，在
  `support/tasks.json` 写标题，并在 `support/scope.json` 加同 id 的 case。
- 构建 wheel 时，`setup.py` 会将根目录的 `compatibility.json` 复制到包内。
  发布前按[测试指南](testing.md)运行主机测试、构建和打包检查。

## 框架升级时如何保留套件和任务证据

[核对导入来源](upstream-guide.md)后，在固定的上游源码和权重上实测，记录实际使用的
Jittor 完整提交和设备数。导入任务证据时，`--record` 和 `--record-example` 都要求
`framework_commit` 与 `compatibility.json` 的 `framework_source.commit` 一致，
`upstream_commit` 与 `upstream/lock.json` 的 `commit` 一致。
两种导入方式都要求提供正整数 `device_count`。新的任务运行 ID 以 `@提交` 结尾。
`--check` 会复核所有带该后缀的记录，包括复验前的记录。
`support/results.json` 中无后缀的旧记录若缺少设备数，验证页显示“未记录”。请勿按型号或可见设备数补填。

复验 MaxViT 冒烟测试时，为每种可用设备分别指定 `--device` 和证据文件路径。

导入新套件证据前，核对[运行器](testing.md)写入的 `framework_sources` 中两项来源和
`framework_commit`。确认 `nodes` 为非空列表，逐一核对测试 ID 是否为非空白字符串并与同次生成的 `.junit.xml` 一致。若运行器未生成新证据，
请勿把原有 JSON 当作本次结果导入。保留原始记录，勿为旧运行补填来源。

当前套件记录以 `<套件>:<设备>` 为键，`backend` 必须为 `jittor`。测试路径变更后，重新运行受影响的套件。
历史记录保留当时的选择，无需按当前声明补填或修改。

更换框架提交前，先在新提交上复验本地可测的所有已通过套件和任务，确认通过后再合并。

导入新套件前，按日志在报告副本中填写实际使用的设备数 `device_count`（正整数）。
保留原始 JSON 和 XML。历史套件缺少设备数时，验证页显示“未记录”。

在 `support/results.json` 中，将原先通过的套件记录从 `suites` 原样移到
`historical_suites`，使用唯一键 `<套件>:<设备>@<原 Jittor 完整提交>`。
即使暂时缺少硬件，历史通过和原提交仍会显示。复验后，将 `JITTOR_DEVICE` 设为记录中的 `device`，使用
`python tools/support_matrix.py --record-suite "$STATE/smoke.json" --device "$JITTOR_DEVICE"`
导入已核对的当前套件记录。导入要求 `framework_commit` 匹配当前 pin，
并拒绝覆盖其他提交的记录。导入成功后仍需在[验证记录](validation.md)中核对套件状态。
有错误或退出码非零的当前记录保留为“部分验证”，不能移入历史通过记录。

任务缺少相应硬件时，在
`support/scope.json` 中将对应任务标为 `historical_pass`，保留原 `run_id` 和验证范围。
检查 `official_runs` 和 `example_runs` 中的所有键，确保两组记录没有共用的运行 ID。
即使多次运行使用同一框架提交，也要核对关联记录的设备和[上游示例路径](testing.md#任务通过证据)。
保留历史通过前，确认关联的官方测试记录中 `backend` 为 `jittor`，`nodes` 列出了已执行的测试，pytest 退出码为 0，且适用节点无失败、错误或跳过。
旧记录缺少提交时不得推测补填。复验通过后可直接导入新记录，恢复为 `bounded_pass`。
运行 `python tools/support_matrix.py` 重新生成中英文页面，再执行 `python tools/support_matrix.py --check`。
