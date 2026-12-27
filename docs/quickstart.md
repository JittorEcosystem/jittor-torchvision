# 安装与使用

如果已安装集成 wheel，可在仓库外查看随包发布的版本声明。

```bash
python -I -c 'import jittor_torchvision as tv; print(tv.compatibility())'
```

1. 安装 wheel 时，pip 从 [uyzhang/jittor](https://github.com/uyzhang/jittor) 的同一提交
   `f0e8625527aa39b62280ba936ada1c791ac2158d` 安装 `jittor` 和 `jittor-compat`（均为 `2.0.2`）。
   收集套件证据时，请在干净环境中安装集成 wheel 并让 pip 解析依赖，保留[来源记录](testing.md)。
   设置 `JITTOR_TORCH_SHIM=1` 启用 `jittor.compat`。
2. 按[上游指南](upstream-guide.md)检出 `4260301135e34180d865426765487113f84e7707`，确认 Python 从该目录导入 `torchvision`。
3. 先用 `python examples/minimal.py` 确认接入；再在上游 checkout 内按示例自身文档
   运行官方示例（任务与入口见[功能与芯片支持](support.md)）；
4. 运行[上游测试](upstream-guide.md)，将本次生成的 JSON 与 JUnit XML 一起保存。
   MaxViT 冒烟测试请按[测试指南](testing.md)分别运行 CPU 和 CUDA 命令，分开保存报告。
   导入套件前，确认 JSON 中的 `backend` 为 `jittor`，并按 `support/upstream-suites.json` 核对套件名和测试路径。
   `nodes` 须为非空列表，每个测试 ID 都须是非空白字符串。
   将套件记录与[任务证据](testing.md#任务通过证据)分开保存。逐项核对设备、上游路径和第 2 步的提交（`upstream_commit`）。
   为官方测试和独立示例使用不同的任务运行 ID。
   用官方测试验证任务时，还须确认 `backend` 为 `jittor`，`exit_code`、`failed`、`errors` 和 `skipped` 均为 0。
   按[开发指南](development.md)记录 Jittor 提交、环境与结果，在任务 JSON 的 `device_count` 中填写实际使用的设备数。

原因：transforms（resize/interpolate）、算子（NMS、roi_align）是被上层到处隐式依赖的兼容面。

在[验证记录](validation.md)中核对套件实测的 Jittor 提交、错误数和 pytest 退出码。历史通过仅适用于当时的运行。
