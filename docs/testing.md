# 测试与验证

运行 `run_upstream_tests.py` 前，在测试环境中按[上游指南](upstream-guide.md)核对导入路径。

```bash
python tools/run_host_tests.py           # pin、任务/范围模型与上游示例清单（pytest）
python -m build                          # 先构建 sdist，再从 sdist 构建 wheel
python tools/check_package.py            # 核对 dist/ 中的产物
python tools/support_matrix.py --check   # 核对套件及任务的框架提交、生成页面和上游快照
JT_USE_CUDA=0 JT_BACKEND_FALLBACK=error python tools/run_upstream_tests.py --suite smoke --device cpu --evidence "$STATE/smoke.json"
```

在环境中选定一张 GPU 后，另存 CUDA 运行报告。

```bash
JT_USE_CUDA=1 JT_BACKEND_FALLBACK=error python tools/run_upstream_tests.py --suite smoke --device cuda --evidence "$STATE/smoke-cuda.json"
```

`smoke` 中两个 MaxViT 测试调用 `torch.randn` 时均未指定设备。
收集测试前，运行器设置 CPU 或 CUDA 默认设备，并检查新建张量所在的设备。
若设备不符，运行停止，保留原有报告。CPU 型号由 `lscpu` 读取，无法读取时可用
`--hardware` 传入实测型号。CUDA 验证在 pytest 进程中查询当前 GPU。
`models` 套件仍沿用自身的设备选择方式。

## 套件运行时来源

收集测试前，pytest 进程会核对 `jittor` 和 `jittor-compat` 的版本与 `direct_url.json`。
两者都须来自 `pyproject.toml` 固定到完整提交的归档，只有后者使用 `compat` 子目录。
运行器按安装清单 `RECORD` 核对框架文件的 SHA-256，检查两个包的实际导入路径，
并确认 `torch` 由该 Jittor 提供。新证据的 `framework_sources` 记录两个归档来源。

来源缺失或不符时，运行器报错并保留已有 JSON。请在干净环境中用 pip 安装集成 wheel
及其依赖。仅有相同版本号的本地 wheel 或可编辑安装无法提供所需的归档记录。

## 套件报告

上面的命令将证据写入 `smoke.json`，并将同次运行的 JUnit 报告保存为 `smoke.json.junit.xml`。
每次调用都在独立的临时目录中收集运行时来源和 XML。运行器拒绝通过 `--pytest-arg`
传入 `--junitxml` 或 `--junit-xml`。如果本次 XML 缺失或无法解析，运行器报错，
原有 JSON 和 XML 保持不变。即使 pytest 返回非零退出码，完整的报告仍会保存以供排查。

运行器在终端末行显示 pytest 退出码和适用节点的统计。测试准备阶段的错误计入 JSON 的 `errors` 字段，
与断言失败分开显示。例如，两个适用节点中一个通过、另一个在准备阶段出错时，末行如下。

```text
exit 1, 2 collected, 1 passed, 0 failed, 1 error, 0 skipped
```

`--record-suite` 和 `--check` 都要求当前套件记录的 `backend` 为 `jittor`，包括部分验证的记录。
当前和历史套件记录的 `nodes` 都必须是非空列表，每个测试 ID 都须是非空白字符串。
即使只执行了一个测试，也须写成 `["test"]`，不能写成 `"test"`。
当前记录的 `suite` 必须是 `support/upstream-suites.json` 声明的名称，`suites` 只能包含该套件，路径列表及顺序须完全一致。
例如，`smoke` 选择的是 `test/test_architecture_ops.py`，不能把这次运行登记为 `models`。

## 套件通过条件

每次运行须有至少一个适用节点，pytest 的 `exit_code` 必须为 0，且适用节点无失败、错误或跳过。
运行器单列 `not_applicable` 节点，每项都须注明理由。排除节点不会改变 pytest 的退出码。
即使所有适用节点都通过，退出码非零或缺失时，该记录仍显示为“部分验证”。
同一设备的当前套件记录须全部通过，支持表才会显示“通过”。

## 任务通过证据

`--record` 和 `--record-example` 都要求任务 JSON 的 `device_count` 为正整数。
根据本次运行日志统计实际参与计算的不同设备。若进程可见四张卡但只用两张，填写 `"device_count": 2`。
记录中的 `device` 须与 `--device` 一致。两种导入方式和 `--check` 都会按 `support/scope.json`
中的 `example` 核对上游路径。历史通过记录也须匹配对应的设备和示例。

两种导入方式都要求 `upstream_commit` 填写本次运行的 torchvision 完整提交，且须与
`upstream/lock.json` 的 `commit` 一致。`--check` 和页面生成会复核所有 `bounded_pass` 任务。
验证页按原记录显示 `historical_pass` 任务的提交，缺失时显示“未记录”。

- 用 `--record-example` 导入时，`upstream_path` 须与示例路径完全一致，如 `references/classification`。
- 用 `--record` 导入时，`suite` 须为示例路径或示例目录内的入口，如 `references/classification/train.py`。
  填写相对上游仓库根目录的路径，不含 `.` 或 `..` 路径段。若提供 `suites`，其唯一的键须与 `suite` 一致。
  若提供 `upstream_path`，须与示例路径完全一致。
- 用 `--record-suite` 导入 `smoke` 等单测套件的运行记录，保留同次运行的 JSON 和 JUnit XML。
  仅凭套件运行无法证明任务通过。

用 `--record` 为任务导入官方测试记录时，`backend` 必须为 `jittor`。
`nodes` 必须是非空列表，列出已执行的测试节点 ID。每个 ID 必须是字符串，不能为空或仅含空白字符。
`exit_code`、`failed`、`errors` 和 `skipped` 都必须为 0。
`--check` 也会检查当前和历史通过任务引用的 `official_runs` 记录。
用 `--record-example` 导入的独立示例无需提供 `backend`、`nodes` 或 pytest 统计字段。

在 `support/results.json` 中，同一个任务运行 ID 不能同时出现在 `official_runs` 和 `example_runs` 中。
即使没有任务引用该 ID，`--check` 和页面生成也会报错并指出重复的 ID。

## 打包与支持状态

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
