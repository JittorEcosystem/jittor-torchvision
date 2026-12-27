# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：121 项通过、0 项跳过（`python tools/run_host_tests.py`）。主机契约覆盖 pin、任务范围、任务运行 ID 唯一性、证据中的源码提交、设备与示例路径、上游快照、套件与官方测试记录的后端、测试选择与节点 ID、来源检查与打包。设备支持需另行实测。

| 设备 | 结果 |
| --- | --- |
| CPU | 通过 · Jittor `891c51320fe9` |
| NVIDIA / CUDA | 通过 · Jittor `891c51320fe9` |
| AMD / ROCm | 未验证 |
| Ascend | 通过（历史记录） · Jittor `f0e8625527aa` |

**官方套件 / CPU**

- `smoke` · 通过 · 采集 2、通过 2、失败 0、错误 0、跳过 0，pytest 退出码 0，硬件 AMD EPYC 9554 64-Core Processor (probe)，设备数 1，torchvision `4260301135e3`，Jittor `891c51320fe960ab6b63730878b4bcf42f0e8e3c`

**官方套件 / NVIDIA / CUDA**

- `smoke` · 通过 · 采集 2、通过 2、失败 0、错误 0、跳过 0，pytest 退出码 0，硬件 NVIDIA GeForce RTX 4090 (probe)，设备数 1，torchvision `4260301135e3`，Jittor `891c51320fe960ab6b63730878b4bcf42f0e8e3c`

**官方套件 / Ascend**

- `smoke` · 通过（历史记录） · 采集 2、通过 2、失败 0、错误 0、跳过 0，pytest 退出码 0，硬件 Ascend 910B3 (probe)，设备数 未记录，torchvision `4260301135e3`，Jittor `f0e8625527aa39b62280ba936ada1c791ac2158d`

<a id="classification"></a>

## 图像分类

上游示例: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过（历史记录） | official suite references/classification/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过（历史记录） | official references/classification/train.py: one epoch on a 2-class ImageFolder plus validation (Acc@1 50.0, Acc@5 100.0) |

运行记录见 [support/results.json](../support/results.json) 中的 `classification:cuda`（torchvision `4260301135e34180d865426765487113f84e7707`，Jittor 提交未记录，设备数 未记录）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:classification:ascend`（torchvision `4260301135e34180d865426765487113f84e7707`，Jittor 提交`f0e8625527aa39b62280ba936ada1c791ac2158d`，设备数 未记录）。

<a id="detection"></a>

## 目标检测

上游示例: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过（历史记录） | official suite references/detection/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 原 Jittor 版本运行官方检测脚本时，Faster R-CNN 的 RPN 匹配器因缺少 torch._assert 退出。候选 f22015a061489625fe551161326456745aac3baa 使用真实 torchvision、Faster R-CNN ResNet-50 FPN v2 和同一份合成 COCO 数据，在单张 Ascend 910B3 上同步完成一轮训练、COCO 评估和 checkpoint 保存，CPU 回退为零，退出码为 0。合成验证集的 bbox AP 为 0。 |

运行记录见 [support/results.json](../support/results.json) 中的 `detection:cuda`（torchvision `4260301135e34180d865426765487113f84e7707`，Jittor 提交未记录，设备数 未记录）。

<a id="optical-flow"></a>

## 光流

上游示例: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过（历史记录） | official suite references/optical_flow/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 原 Jittor 版本运行官方 RAFT-Small 脚本时，在 KittiFlow 读取第一批 16 位光流 PNG 时因 torchvision 图像扩展不可用退出。候选 f22015a061489625fe551161326456745aac3baa 使用真实 torchvision 和同样两份合成 KITTI 样本，在单张 Ascend 910B3 上完成一轮训练，CPU 回退为零，退出码为 0。样本 RGB 通道顺序已与原生 torchvision 解码对拍。 |

运行记录见 [support/results.json](../support/results.json) 中的 `optical-flow:cuda`（torchvision `4260301135e34180d865426765487113f84e7707`，Jittor 提交未记录，设备数 未记录）。

<a id="segmentation"></a>

## 语义分割

上游示例: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过（历史记录） | official suite references/segmentation/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 原 Jittor 版本运行官方分割脚本时，数据增强调用 torch.randint(size=...) 失败，退出码为 1。候选 f22015a061489625fe551161326456745aac3baa 使用真实 torchvision、DeepLabV3 ResNet-50 和同一份合成 COCO 数据，在单张 Ascend 910B3 上完成一轮训练及验证，CPU 回退为零，退出码为 0。从同一候选构建 wheel 并隔离安装后，使用独立编译缓存复跑也完成训练和验证，CPU 回退为零。验证集缺少多个类别，报告的平均 IoU 为 NaN。 |

运行记录见 [support/results.json](../support/results.json) 中的 `segmentation:cuda`（torchvision `4260301135e34180d865426765487113f84e7707`，Jittor 提交未记录，设备数 未记录）。

<a id="similarity"></a>

## 相似度学习

上游示例: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过（历史记录） | official suite references/similarity/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 原 Jittor 版本在全量评估复跑中读取 FashionMNIST 时因缺少 Tensor.ndimension 退出。此前设备端 torch.cdist 复现因申请 102.4 GB ACL workspace 失败。候选提交 262357055e282b03cb80570a8b74dc3a8b34b217 改用矩阵乘法计算欧氏距离，官方脚本在 Ascend 910B3 完成一轮 FashionMNIST 训练、全量测试集评估及 checkpoint 保存。运行使用 backend_fallback=error 和同步执行，退出码为 0，准确率 93.478%，阈值 0.33。使用该 checkpoint，候选 f22015a061489625fe551161326456745aac3baa 在单张 Ascend 910B3 上以零回退复跑了全量测试集评估，准确率仍为 93.478%，阈值为 0.33。 |

运行记录见 [support/results.json](../support/results.json) 中的 `similarity:cuda`（torchvision `4260301135e34180d865426765487113f84e7707`，Jittor 提交未记录，设备数 未记录）。

<a id="depth"></a>

## 深度估计

上游示例: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：references/depth/stereo/train.py 在建模处执行 torchvision.prototype.models.depth.stereo.__dict__[args.model]，而 torchvision 0.29.2 已移除 prototype 模块（安装包里没有 torchvision/prototype），该 reference 无法在本 pin 上运行；数据集（CREStereo/Sintel stereo）也需手动准备。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在原 Jittor 的 Ascend 环境运行固定上游的 references/depth/stereo/train.py --help，在导入 torchvision.prototype.models.depth.stereo 时触发 ModuleNotFoundError。固定上游提交 4260301135e34180d865426765487113f84e7707 的完整源码树中没有 torchvision/prototype，脚本在加载立体数据前停止。该提交的立体深度 README 指向最后保留 prototype 的提交 8b6ba92ce5c48d6db596f6d415a90c128bc5f77b。核对该历史提交的模块入口，确认它导出了 RAFT-Stereo 和 CREStereo。这两个模型在固定提交中缺少上游实现。 |

<a id="video-classification"></a>

## 视频分类

上游示例: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：references/video_classification/train.py 依赖 torchvision 的视频解码面（torchvision.io.read_video / VideoReader），而 torchvision 0.29.2 的 torchvision.io 已不再导出这两个 API（只剩 image 相关），且数据集 Kinetics 需要另行下载；该 reference 无法在本 pin 上运行。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定上游的视频分类目录缺少 utils。将同一提交的分类参考目录加入导入路径后，原 Jittor 环境运行官方脚本仍在读取合成 Kinetics 片段时因缺少 TorchCodec 退出，退出码为 1。候选提交 f22015a061489625fe551161326456745aac3baa 在单张 Ascend 910B3 上完成复验。固定上游脚本加载 Kinetics 时需要本机缺少的 TorchCodec。使用 PyAV 解码五类合成片段、配置五类分类头并补齐单进程归约辅助函数后，R(2+1)D-18 在零回退模式下完成一轮训练和验证，退出码为 0。原始 TorchCodec 和 Kinetics 流程仍待验证。 |
