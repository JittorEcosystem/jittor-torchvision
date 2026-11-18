# 验证记录

[中文](validation.md) · [English](validation.en.md)

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 未验证 |

<a id="classification"></a>

## 图像分类

上游示例: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| NVIDIA / CUDA | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |

<a id="depth"></a>

## 深度估计

上游示例: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| NVIDIA / CUDA | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |

<a id="detection"></a>

## 目标检测

上游示例: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| NVIDIA / CUDA | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |

<a id="optical-flow"></a>

## 光流

上游示例: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| NVIDIA / CUDA | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |

<a id="segmentation"></a>

## 语义分割

上游示例: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| NVIDIA / CUDA | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |

<a id="similarity"></a>

## 相似度学习

上游示例: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| NVIDIA / CUDA | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |

<a id="video-classification"></a>

## 视频分类

上游示例: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| NVIDIA / CUDA | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | torchvision v0.29.2 导入时注册 custom ops，需要 `torch._C.DispatchKeySet` 与完整 dispatcher；`torch.ops.load_library` 已按上游 #18190 改为抛 ImportError，但导入仍止于 `torch._C.DispatchKeySet` |
