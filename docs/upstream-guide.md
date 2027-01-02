# 上游指南

上游仓：https://github.com/pytorch/vision @ `4260301135e34180d865426765487113f84e7707`（版本标记 `v0.29.2`）。

- 官方示例与测试都在上游 checkout 内，按上游 README 的方式运行；本仓不复制示例代码；
- `upstream/lock.json` 固定来源并记录示例清单（路径、类型与入口），
  `support/tasks.json` 就是这份清单的任务视图；
- `upstream/snapshot/` 是选定官方测试与许可证的逐字快照，`upstream/lock.json` 记录每个文件的 SHA-256；
- `support/upstream-suites.json` 列出套件名和快照中的测试路径。运行 `tools/run_upstream_tests.py` 时用 `--suite` 指定其中一个名称。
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

## 核对实际导入的包

shim 也可能提供同名的 `torchvision`。在新终端中激活 Jittor 环境。将 `VISION_DIR`
指向已核对的源码目录，将 `STATE` 指向两个仓库之外、该环境专用的可写目录，两者都用绝对路径。
下面的命令将源码目录排在前面，检查导入 `torch` 后 Python 实际加载的文件。

```bash
export JITTOR_TORCH_SHIM=1
export JITTOR_TORCH_RUNTIME_ROOT="${STATE:?}/tv-shim"
mkdir -p "$JITTOR_TORCH_RUNTIME_ROOT/site-packages"
export PYTHONPATH="${VISION_DIR:?}:$JITTOR_TORCH_RUNTIME_ROOT/site-packages"
python - "$VISION_DIR" <<'PY'
import sys
from pathlib import Path
import torch
import torchvision

expected = Path(sys.argv[1], "torchvision", "__init__.py").resolve()
loaded = Path(torchvision.__file__).resolve()
if loaded != expected:
    raise SystemExit(f"Expected {expected}, loaded {loaded}")
print(loaded)
PY
```

检查通过后，在同一终端继续运行。若导入失败或路径不符，先查明原因再采集证据。
原生 PyTorch 环境应在独立终端运行，避免继承这些变量。

在该 Jittor 提交上，套件报告中的 `versions.torchvision` 可能来自 shim 的发行元数据（`0.26.0`）。
核对上面的文件路径和 checkout 提交，确认实际运行的源码。
运行 MaxViT 冒烟测试时，显式选择 `--device cpu` 或 `--device cuda`。

继续在同一环境中按[测试指南](testing.md)运行套件。运行器会核对两个框架包的来源，
并管理 JUnit 输出路径。请勿用 `--pytest-arg` 重定向报告。
套件和任务引用的官方测试记录都要求 `backend` 为 `jittor`。`device` 标识运行设备（如 `cpu`）。
`nodes` 列出已执行的测试 ID，必须是非空列表，每个 ID 都须是非空白字符串。
即使 pytest 退出码为 0，JSON 中的 `failed`、`errors` 或 `skipped` 只要有一项非零，该记录就不能证明任务通过。
套件与示例任务分开登记。按[开发指南](development.md)登记任务前，核对设备和上游示例路径，
并从源码或构建记录核对 Jittor 完整提交。
根据本次运行日志核对任务实际使用的设备数，写入任务 JSON 的 `device_count`。
将本次运行的 `git -C "$VISION_DIR" rev-parse HEAD` 输出填入任务 JSON 的 `upstream_commit`。
登记任务时，官方测试与独立示例须使用不同的运行 ID。
