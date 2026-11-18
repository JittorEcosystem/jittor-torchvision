# 快速开始

1. 按 Jittor 的方式安装 `2.0.2`（`0a23c2410cf3571e15200466b4caf4019f90d8cf`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 安装上游 `torchvision` 到这个提交：`https://github.com/pytorch/vision` @ `4260301135e34180d865426765487113f84e7707`；
3. 用官方 API 原样使用，不引用本仓的任何运行时补丁；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证状态](validation.md)。

原因：transforms（resize/interpolate）、算子（NMS、roi_align）是被上层到处隐式依赖的兼容面。

本 checkout 尚未做过设备验证，命令以上游文档为准。
