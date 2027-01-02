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
| NVIDIA / CUDA | 通过（历史记录） | 历史通过记录覆盖官方套件 references/classification/train.py。2027-01-02 在单张独占 NVIDIA GeForce RTX 4090 上使用已合入主线的无补丁 Jittor/jittor master@e9c108ef8cd256461451d62d361b5b8f4b03cc4d 复验（严格 FP32、关闭 TF32、backend_fallback=error、回退为 0）：未修改的 references/classification/train.py（resnet18、10 类合成 ImageFolder，1 轮训练+验证）退出码 0，Acc@1 10.000、Acc@5 50.000。严格 L2/L3 三步对拍与独占稳态测速（B=32, 224x224，速度对比双方均关闭 cuDNN deterministic 以保证公平）：ResNet-18 首步 loss |d|=0.0、logits max_abs=2.98e-6（torch.compile 对照 3.25e-6）、62 项 dW min_cos=0.99998、eval cos=0.999995，稳态训练 14.03 ms（2280.3 img/s）快于原生 eager 14.73 ms 与 compile 16.39 ms（1.050x / 1.168x），评估 3.35 ms（9565.1 img/s）快于 3.88 ms / 4.23 ms（1.159x / 1.265x）；ResNet-50 首步 loss |d|=1.43e-6、logits max_abs=3.74e-5（compile 对照 5.61e-5）、161 项 dW min_cos=0.99974，稳态训练 44.86 ms（713.3 img/s）快于 eager 50.59 ms 与 compile 53.59 ms（1.128x / 1.195x），评估 9.97 ms（3210.4 img/s）快于 14.20 ms / 15.19 ms（1.425x / 1.524x）。因 compatibility.json 仍固定在旧提交，当前保持历史通过状态。 |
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
| NVIDIA / CUDA | 通过（历史记录） | 历史通过记录覆盖官方套件 references/detection/train.py。2027-01-02 在单张独占 NVIDIA GeForce RTX 4090 上复核：在无补丁 Jittor/jittor master@e9c108ef8 上，纯 Python 上游 torchvision@42603011 因缺少编译扩展 _C_stable 在 torchvision.ops.{boxes,roi_align} 的 _assert_has_ops() 处失败。已提交两项主仓 PR（待合入）：Jittor/jittor#19687（在 torch.ops 注册 torchvision::{roi_align,qroi_align,deform_conv2d} 并在 _has_ops() 为 False 时通过 module_patcher 将 torchvision.ops.{boxes,roi_align,deform_conv} 接入 Jittor 原生算子）与 Jittor/jittor#19693（融合 CUDA RoI Align 训练前向与反向内核）。叠加候选验证（严格 FP32、关闭 TF32、backend_fallback=error、回退为 0）：未修改的 references/detection/train.py 对 fasterrcnn_resnet50_fpn_v2 与 maskrcnn_resnet50_fpn_v2 均完成 1 轮合成 COCO 训练、COCO bbox/segm 评估与 checkpoint 保存（退出码 0）。严格 L2/L3 对拍（B=2，固定采样器）：fasterrcnn 首步 loss_objectness |d|=2.38e-7、loss_rpn_box_reg |d|=1.65e-7、loss_box_reg |d|=3.61e-8、loss_classifier |d|=2.51e-4、209 项 dW min_cos=0.9824，低阈值（0.005）评估 100/100 标签全一致、boxes max_abs=2.11e-3 px、scores max_abs=1.50e-5；maskrcnn 首步 total_loss |d|=4.77e-6（loss_mask |d|=5.30e-6）、225 项 dW min_cos=0.9881，低阈值评估 100/100 标签全一致、masks cos>=0.999998。独占稳态测速（B=2）：fasterrcnn 评估 42.41 ms（47.2 img/s）快于原生 eager 44.26 ms 与 compile 45.64 ms（1.044x / 1.076x），训练 147.65 ms 经 PR #19693 配对 A/B 由 149.52 ms 降至 140.28 ms（14.3 img/s，-6.2% / 1.066x，对照原生 eager 135.59 ms / compile 230.98 ms）；maskrcnn 评估 46.55 ms（原生 45.61 / 46.44 ms），训练热态稳态经 PR #19693 由 157.35-158.63 ms 降至 146.29 ms（13.7 img/s，-7.1% / 1.076x 并消除动态 grid_size 复合重编译卡顿，对照原生 eager 140.24 ms / compile 236.95 ms）。因 PR #19687 与 #19693 尚未合入且 compatibility.json 尚未换 pin，当前保持历史通过状态。 |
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
| NVIDIA / CUDA | 阻塞 | 2026-12-27 在登录节点的 NVIDIA GeForce RTX 4090 上，用独立原生 PyTorch 2.11.0+cu128 / torchvision 0.26.0+cu128 复核固定上游提交 4260301135e34180d865426765487113f84e7707。`references/depth/stereo/train.py --help` 在第 11 行导入 torchvision.prototype.models.depth.stereo 时以 ModuleNotFoundError 退出（exit code 1）。对完整固定源码树做的 SHA-256 清单显示 torchvision/prototype 目录和跟踪文件均不存在，故执行在加载模型、数据、CUDA 算子和梯度之前停止。这是上游 reference 与固定 torchvision 源码不一致造成的阻塞，与 Jittor backend 无关，因此本轮没有可合法记录的 L2/L3 对拍、训练轨迹或稳态速度数据；CREStereo/Sintel 数据也仍需手动准备。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在原 Jittor 的 Ascend 环境运行固定上游的 references/depth/stereo/train.py --help，在导入 torchvision.prototype.models.depth.stereo 时触发 ModuleNotFoundError。固定上游提交 4260301135e34180d865426765487113f84e7707 的完整源码树中没有 torchvision/prototype，脚本在加载立体数据前停止。该提交的立体深度 README 指向最后保留 prototype 的提交 8b6ba92ce5c48d6db596f6d415a90c128bc5f77b。核对该历史提交的模块入口，确认它导出了 RAFT-Stereo 和 CREStereo。这两个模型在固定提交中缺少上游实现。 |

<a id="video-classification"></a>

## 视频分类

上游示例: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 2027-01-02 在单张独占 NVIDIA GeForce RTX 4090 上使用已合入主线的无补丁 Jittor/jittor master@e9c108ef8cd256461451d62d361b5b8f4b03cc4d（已包含全部核心修复与优化 PR #19598/#19599/#19602/#19608）复验固定上游提交 4260301135e34180d865426765487113f84e7707（严格 FP32、关闭 TF32、backend_fallback=error、回退为 0）：未修改的 references/video_classification/train.py（r2plus1d_18、400 类合成 Kinetics 目录、clip-len=8、batch-size=16，1 轮训练+验证+checkpoint 保存）在无任何未合入补丁下直接退出码 0（稳态约 121 clips/s）；视频解码与变换与原生 torchcodec 0.11.1+cpu 逐比特一致（metadata 完全一致，uint8 max_abs=0，FP32 max_abs=0.0，cos=1.0）；r2plus1d_18 严格 L2/L3 三步对拍（B=4, T=8, 112x112, lr=1e-4）首步 loss |d|=1.91e-6、logits max_abs=4.38e-6（cos=1.0）、113 项 dW min_cos=0.99982、dx cos=0.99988，第 2 步 logits max_abs=5.36e-2（优于 torch.compile 对照 6.29e-2），eval top5_exact=True；独占稳态测速（B=8, T=8, 112x112，双方均关闭 cuDNN deterministic 以保证公平）：Jittor 训练 64.98 ms/step（123.1 clips/s）快于原生 eager 76.05 ms 与 compile 74.55 ms（1.170x / 1.147x），评估 18.02 ms（444.0 clips/s）快于 eager 24.80 ms 与 compile 23.26 ms（1.376x / 1.291x）。主线已完全打通且无未合入依赖，仅待 compatibility.json 换 pin 及完整 Kinetics 数据集准备完成后升级状态，当前保持阻塞状态。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定上游的视频分类目录缺少 utils。将同一提交的分类参考目录加入导入路径后，原 Jittor 环境运行官方脚本仍在读取合成 Kinetics 片段时因缺少 TorchCodec 退出，退出码为 1。候选提交 f22015a061489625fe551161326456745aac3baa 在单张 Ascend 910B3 上完成复验。固定上游脚本加载 Kinetics 时需要本机缺少的 TorchCodec。使用 PyAV 解码五类合成片段、配置五类分类头并补齐单进程归约辅助函数后，R(2+1)D-18 在零回退模式下完成一轮训练和验证，退出码为 0。原始 TorchCodec 和 Kinetics 流程仍待验证。 |
