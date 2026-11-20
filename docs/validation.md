# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 通过 |

**官方套件 / Ascend**

- `smoke`：采集 2、通过 2、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `4260301135e3`

<a id="classification"></a>

## 图像分类

上游示例: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite references/classification/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official references/classification/train.py: one epoch on a 2-class ImageFolder plus validation (Acc@1 50.0, Acc@5 100.0) |

运行记录见 [support/results.json](../support/results.json) 中的 `classification:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:classification:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="detection"></a>

## 目标检测

上游示例: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite references/detection/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定 Jittor 版本的 Ascend 验收仍阻塞。后续兼容层候选用真实 torchvision、Faster R-CNN ResNet-50 FPN v2 和合成 COCO 跑完一轮训练及评估，退出码为 0。该次 ACL 记录了 3 次 reindex/void 回退到 CPU。随后严格模式重试在第二批次触发 SIGSEGV。关闭异步执行后，一轮训练和评估以状态 0 退出。后续候选改用设备端 NMS 和 CANN ROI Align，再次完成一轮训练和 COCO 评估，启用 backend_fallback=error，退出码为 0。CPU torchvision 对照验证了 NMS 以及 ROI Align 的前向和输入梯度。从本地提交 4a164588060f50aac58de67d94fa006a259228cf 构建并隔离安装的 wheel 上也完成零回退复跑。固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `detection:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="optical-flow"></a>

## 光流

上游示例: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite references/optical_flow/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定 Jittor 版本的 Ascend 验收仍阻塞。后续兼容层候选已通过真实 torchvision 的 KittiFlow 读取两份合成样本，并补齐 torch.mean(dim=元组, keepdim=True)。特征图切分与 randint 的修复已通过 CPU 和 Ascend 定向验证。拼接分配修复通过了显式 ACL 上下文中的 CPU 坐标网格复现。进一步接入 ACL 二维网格采样及双线性上采样，两者的前向和反向均与原生 torch_npu 对拍通过。候选工作树上的官方 RAFT-Small 用两份经过原生 torchvision 解码对拍的 RGB 顺序合成 KITTI 样本完成一轮训练，启用 backend_fallback=error，退出码为 0。从本地提交 4a164588060f50aac58de67d94fa006a259228cf 构建并隔离安装的 wheel 上，官方脚本同样完成零回退复跑。固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `optical-flow:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="segmentation"></a>

## 语义分割

上游示例: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite references/segmentation/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定 Jittor 版本的 Ascend 验收仍阻塞。候选工作树用真实 torchvision、DeepLabV3 ResNet-50 和合成 COCO 跑完一轮训练及验证。ACL 对角线提取改用设备端 gather 后，以 backend_fallback=error 运行并以状态 0 退出。合成验证集缺少多个类别，平均 IoU 为 NaN。隔离安装本地候选 4a164588060f50aac58de67d94fa006a259228cf 的 wheel 后，仍以零回退完成训练和验证。固定版本的验收仍待完成。 候选 b9d550b0d 修复异步执行释放顺序后，官方脚本在 Ascend 910B3 上以零回退完成一轮训练和验证。 |

运行记录见 [support/results.json](../support/results.json) 中的 `segmentation:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="similarity"></a>

## 相似度学习

上游示例: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite references/similarity/train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定 Jittor 版本的评估因 torch.cdist 申请 102.4 GB ACL workspace 失败。候选提交 262357055e282b03cb80570a8b74dc3a8b34b217 改用矩阵乘法计算欧氏距离，官方脚本在 Ascend 910B3 完成一轮 FashionMNIST 训练、全量测试集评估及 checkpoint 保存。运行使用 backend_fallback=error 和同步执行，退出码为 0，准确率 93.478%，阈值 0.33。固定版本验收待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `similarity:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="depth"></a>

## 深度估计

上游示例: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：references/depth/stereo/train.py 在建模处执行 torchvision.prototype.models.depth.stereo.__dict__[args.model]，而 torchvision 0.29.2 已移除 prototype 模块（安装包里没有 torchvision/prototype），该 reference 无法在本 pin 上运行；数据集（CREStereo/Sintel stereo）也需手动准备。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 Ascend 候选环境运行固定上游的 references/depth/stereo/train.py --help，在导入 torchvision.prototype.models.depth.stereo 时触发 ModuleNotFoundError。安装的 torchvision 0.29.2 缺少该包，脚本在加载立体数据前停止。 |

<a id="video-classification"></a>

## 视频分类

上游示例: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：references/video_classification/train.py 依赖 torchvision 的视频解码面（torchvision.io.read_video / VideoReader），而 torchvision 0.29.2 的 torchvision.io 已不再导出这两个 API（只剩 image 相关），且数据集 Kinetics 需要另行下载；该 reference 无法在本 pin 上运行。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定 Jittor 版本的 Ascend 验收仍阻塞。候选提交 a4251b50119f7766535d0554450b19cf2f0f07f3 提供设备端 Conv3d，已验证前向和两项梯度。固定上游脚本加载 Kinetics 时需要本机缺少的 TorchCodec。使用 PyAV 解码五类合成片段、配置五类分类头并补齐单进程归约辅助函数后，R(2+1)D-18 在零回退模式下完成一轮训练和验证，退出码为 0。原始 TorchCodec 和 Kinetics 流程仍待验证。 |
