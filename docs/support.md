# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测在前，上游示例按任务顺序列出。点击设备状态查看验证范围、运行记录或阻塞原因。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [已验证](validation.md#unit-tests)<br>2 个选定测试节点 |
| [图像分类](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification) | [未验证](validation.md#classification) | [已验证](validation.md#classification)<br>1 条运行记录 | [不适用](validation.md#classification) | [已验证](validation.md#classification)<br>1 条运行记录 |
| [深度估计](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth) | [未验证](validation.md#depth) | [阻塞](validation.md#depth) | [不适用](validation.md#depth) | [阻塞](validation.md#depth) |
| [目标检测](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection) | [未验证](validation.md#detection) | [已验证](validation.md#detection)<br>1 条运行记录 | [不适用](validation.md#detection) | [阻塞](validation.md#detection) |
| [光流](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow) | [未验证](validation.md#optical-flow) | [已验证](validation.md#optical-flow)<br>1 条运行记录 | [不适用](validation.md#optical-flow) | [阻塞](validation.md#optical-flow) |
| [语义分割](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation) | [未验证](validation.md#segmentation) | [已验证](validation.md#segmentation)<br>1 条运行记录 | [不适用](validation.md#segmentation) | [阻塞](validation.md#segmentation) |
| [相似度学习](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity) | [未验证](validation.md#similarity) | [已验证](validation.md#similarity)<br>1 条运行记录 | [不适用](validation.md#similarity) | [阻塞](validation.md#similarity) |
| [视频分类](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification) | [未验证](validation.md#video-classification) | [阻塞](validation.md#video-classification) | [不适用](validation.md#video-classification) | [阻塞](validation.md#video-classification) |
