# 安装与使用

1. 按 Jittor 的方式安装 `2.0.2`（`c5af1af9581669669cc2dce5965cd7367d486274`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 在 `https://github.com/pytorch/vision` 按固定提交 `4260301135e34180d865426765487113f84e7707` 取上游 checkout；
3. 先用 `python examples/minimal.py` 确认接入；再在上游 checkout 内按示例自身文档
   运行官方示例（任务与入口见[功能与芯片支持](support.md)）；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证记录](validation.md)。

原因：transforms（resize/interpolate）、算子（NMS、roi_align）是被上层到处隐式依赖的兼容面。

本 checkout 尚未做过设备验证，命令以上游文档为准。
