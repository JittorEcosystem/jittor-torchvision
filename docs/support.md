# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

先列出上游单测，再列出官方任务。有通过记录的任务排在前面，其次是部分验证的任务。任务名链接到固定提交的上游示例，设备状态链接到验证记录。当前和历史任务通过记录的设备与上游路径须匹配对应任务。选定测试记录和官方示例记录不能共用同一个运行 ID。新记录须注明实际使用的设备数。套件运行器在收集测试前核对 Jittor 和 compat 来源，只从本次 pytest 生成的 JUnit 报告读取节点。当前套件记录的 `backend` 必须为 `jittor`，套件名和测试路径须与 `support/upstream-suites.json` 一致。

当前集成固定使用 [torchvision v0.29.2](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707) 和 [Jittor 2.0.0](https://github.com/Jittor/jittor/tree/891c51320fe960ab6b63730878b4bcf42f0e8e3c)。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 项目 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [上游单测](testing.md) | [通过](validation.md#unit-tests) · Jittor `891c51320fe9`<br>2 个选定测试节点 | [通过](validation.md#unit-tests) · Jittor `891c51320fe9`<br>2 个选定测试节点 | [未验证](validation.md#unit-tests) | [通过（历史记录）](validation.md#unit-tests) · Jittor `f0e8625527aa`<br>2 个选定测试节点 |
| [图像分类](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification) | [未验证](validation.md#classification) | [通过（历史记录）](validation.md#classification)<br>选定测试记录 | [不适用](validation.md#classification) | [通过（历史记录）](validation.md#classification)<br>官方示例记录 |
| [目标检测](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection) | [未验证](validation.md#detection) | [通过（历史记录）](validation.md#detection)<br>选定测试记录 | [不适用](validation.md#detection) | [阻塞](validation.md#detection) |
| [光流](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow) | [未验证](validation.md#optical-flow) | [通过（历史记录）](validation.md#optical-flow)<br>选定测试记录 | [不适用](validation.md#optical-flow) | [阻塞](validation.md#optical-flow) |
| [语义分割](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation) | [未验证](validation.md#segmentation) | [通过（历史记录）](validation.md#segmentation)<br>选定测试记录 | [不适用](validation.md#segmentation) | [阻塞](validation.md#segmentation) |
| [相似度学习](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity) | [未验证](validation.md#similarity) | [通过（历史记录）](validation.md#similarity)<br>选定测试记录 | [不适用](validation.md#similarity) | [阻塞](validation.md#similarity) |
| [深度估计](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth) | [未验证](validation.md#depth) | [阻塞](validation.md#depth) | [不适用](validation.md#depth) | [阻塞](validation.md#depth) |
| [视频分类](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification) | [未验证](validation.md#video-classification) | [阻塞](validation.md#video-classification) | [不适用](validation.md#video-classification) | [阻塞](validation.md#video-classification) |

通过指记录中的选定范围已通过。当前任务通过记录须与固定的 torchvision 和 Jittor 提交一致。历史通过仅适用于当时的运行。部分验证表示覆盖不完整或套件未通过。套件记录的 `nodes` 须为非空列表，每个测试 ID 都须是非空白字符串。套件通过要求至少执行一个适用节点，pytest 退出码为 0，且适用节点无失败、错误或跳过。当前和历史任务通过所引用的官方测试记录也必须满足这些条件，且 `backend` 必须为 `jittor`。阻塞表示当前条件下无法完成验收。未验证表示尚无验收结论。不适用表示该项不在此设备的验收范围内。
