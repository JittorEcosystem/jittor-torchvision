# 测试与验证

运行 `run_upstream_tests.py` 前，在测试环境中按[上游指南](upstream-guide.md)核对导入路径。

```bash
python tools/run_host_tests.py           # pin、任务/范围模型与上游示例清单（pytest）
python -m build                          # 先构建 sdist，再从 sdist 构建 wheel
python tools/check_package.py            # 核对 dist/ 中的产物
python tools/support_matrix.py --check   # 核对套件及任务的框架提交、生成页面和上游快照
python tools/run_upstream_tests.py --suite smoke --evidence "$STATE/smoke.json"
```

打包检查将 sdist 根目录和 wheel 包内的 `compatibility.json` 与仓库根目录的原件逐字节比对。
检查脚本使用 `build` 依赖的 `packaging` 离线解析两种产物的 `Requires-Dist`。
`jittor` 和 `jittor-compat` 必须各声明一次，指向 `framework_source` 指定的仓库和提交，
且只有后者带 `#subdirectory=compat`。
CI 还会在仓库外用 `--no-deps` 安装 wheel，用 `python -I` 核对
`jittor_torchvision.compatibility()` 返回的完整内容。

主机契约涵盖 pin、打包、任务与范围模型和上游示例清单，无法证明设备支持。
`--check` 要求当前套件记录和 `bounded_pass` 任务都提供与当前 pin 一致的 `framework_commit`。
支持表按提交分列当前套件和历史通过记录的节点数。
[验证记录](validation.md)中的“通过（历史记录）”仅表示当次运行成功。复验流程见[开发与维护](development.md)。
