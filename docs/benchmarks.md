# 测速

[中文](benchmarks.md) · [English](benchmarks.en.md)

本 checkout **尚无设备测速记录**，下表只固定口径，等第一次真实运行后填入。

测速前，在 Jittor 环境中[核对导入来源](upstream-guide.md)，在原生环境中独立确认源码版本。
两侧使用同一上游版本与 commit、同一输入、同一 dtype 与 seed，预热后取稳态中位数。
原生参考在独立环境里用相同配置测量。记录实测的 Jittor 提交、卡型与设备数。
对拍双方须使用相同的物理设备。若将运行结果用于任务验收，按实际使用的设备数填写 `device_count`。
[套件运行器](testing.md)生成的 JSON 和 JUnit XML 只记录该次 pytest 运行。
引用 Jittor 套件结果时，确认 `backend` 为 `jittor`，并注明 JSON 中的套件名和选定测试路径。
引用 MaxViT 冒烟测试时，核对报告中的 CPU 或 GPU 型号与实际运行设备是否一致。
确认 `nodes` 为非空列表，每个测试 ID 都是非空白字符串。
套件结果单独登记。引用[任务证据](testing.md#任务通过证据)前，核对设备、上游示例路径及两侧实测的 `upstream_commit`。
确认所引用的 `run_id` 只出现在 `official_runs` 或 `example_runs` 其中一组中。
若任务使用官方测试记录，还须确认 `backend` 为 `jittor`，pytest 退出码为 0，且适用节点无失败、错误或跳过。
测速进程需单独核对框架来源。当前提交的延迟和吞吐量需单独实测。
Jittor 侧要求零 fallback 且输出张量确实在目标设备上。

| 任务 | 工作负载 | Jittor 中位数 | 原生中位数 | 比值 |
|---|---|---|---|---|
| 待记录 | 待记录 | — | — | — |

工作负载就是 `support/tasks.json` 里的上游官方示例；在上游 checkout 内按示例自身文档
运行（链接见[功能与芯片支持](support.md)）。调用方负责在两侧固定上游版本、设备、dtype、
seed 与输入规模；只有同窗口的背靠背配对可以比较（机器负载会波动）。冷启动（首次编译）
不计入稳态。
