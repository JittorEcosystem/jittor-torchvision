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
| Ascend | 已验证 |

**官方套件 / Ascend**

- `smoke`：采集 2、通过 2、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `4260301135e3`

<a id="classification"></a>

## 图像分类

上游示例: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定框架在 RandomResizedCrop 的原地 uniform_ 处报叶张量错误。Jittor 10ba0dd82 加 LocalResponseNorm 候选在 RTX 4090 上运行原版 ResNet-18 分类脚本，训练覆盖全部 50,000 张 CIFAR-10 图像。Jittor 和原生 Torchvision 重载同一模型张量，在 10,000 张测试图上 Top-1 均为 44.60%，Top-5 均为 92.02%。严格 FP32 的 40 张对拍图预处理一致，logits 最大差 2.62e-6，Jittor 回退 0 次。作业 195635、195656、195665、195670。 [验证记录](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7044911050) 锁定源码加 empty 叶张量修复后，原版裁剪进入 randint(size=...) 并因缺少该签名停止。加上现有签名修复后，原版 ResNet-18 在 RTX 4090 上用同样的初值和 150 张 CIFAR-10 图各完成三步。三批预处理输入逐值一致，首步 logits 和损失在容差内。首步梯度有 8,192 个元素超差，更新后参数有 35 个超差，末步损失相差 0.02925，CUDA 回退 0 次。作业 199004、199008。 [三步对拍](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7080142753) 当前集成版在原版优化器设置中缺少 LocalResponseNorm。加入 #18218 的实现后，在 RTX 4090 上以 FP32 FMA 复跑同样的 150 张图和三步。输入逐值一致，MaxPool 平局值、索引和梯度的独立对照逐值一致。首步梯度有 8,190 个元素超差，末步损失相差 0.030008，CUDA 回退 0 次。作业 199069、199072。 [集成候选对拍](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7081440751) 首步追踪定位到 layer3.1 残差相加后的一个 ReLU 输入跨过零点，原生为 +7.27e-6，Jittor 为 -2.98e-7。输入梯度在该门控后出现八个观测点中唯一的超差，幅度 1.66e-5。真实 CUDA 单算子复放共用相同操作数时逐值一致，仅替换跨零激活可复现单个梯度被屏蔽。作业 199102、199105。 [首步追踪和复放](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7081679128) 在真实首批数据上，残差加法逐值匹配本地两个操作数。归档 Conv2 共享操作数复放中，将 Jittor 底层 benchmark 从默认测选切到显式 False 后，17 个前向超差值降为 0。两种设置的孤立输入梯度和权重梯度都在容差内。两侧整网都用 False 跑三步时，首步梯度仍有 1,741,013 个元素超差，CUDA 回退 0 次。作业 199110、199123、199133、199154。 [卷积前向复放](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7082029280) [三步复测和反向](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7082302657) benchmark 显式关闭时，首步追踪在 layer4.0 残差相加后的 ReLU 找到一个跨零点。同一处激活从原生 -1.25e-6 变为 Jittor +7.03e-6，经过门控后梯度差为 2.75e-4。layer4.1 的四处梯度对照在容差内。四次 ReLU 使用相同输入和上游梯度复放，前向及反向逐值一致。CUDA 回退 0 次。作业 199185。 [layer4 首步追踪](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7082638282) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official references/classification/train.py: one epoch on a 2-class ImageFolder plus validation (Acc@1 50.0, Acc@5 100.0) |

证据：`support/results.json` 的 `example:classification:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="depth"></a>

## 深度估计

上游示例: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | Torchvision 0.29.2 的原版 stereo/train.py 在导入阶段缺少 torchvision.prototype。在 RTX 4090 节点上，锁定 Jittor 与原生 PyTorch 同样复现该错误。完整训练还需立体视觉数据。作业 195772。 [验证记录](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7046678076) 已从上游删除 prototype 前的提交 4252acbe 恢复 RAFT-Stereo 模型模块供隔离对照，保留当前 pin 的原版级联评估脚本和官方 SceneFlow 权重。原生 Torch 用 torchrun 单 rank 在 RTX 4090 评完 KITTI 2015 全部 200 对标注图，384×512、每对 10 次循环更新，MAE 20.2551。首次直接启动的运行在评完后因最终归约缺少 process group 停止。作业 196627、196633。锁定 Jittor 用同一历史模型模块推进到严格权重加载，因 InstanceNorm 默认 affine 不一致而缺少权重键。196628 复现。仅加入 InstanceNorm 修复后，开始处理验证图时暴露 CPU 缩放内部设备混用。再加入插值设备修复，候选在 RTX 4090 完成同一 200 对图的全部评估，每对 10 次更新，MAE 20.25398、RMSE 22.93700，原生为 20.25514 和 22.93867。Jittor CUDA 回退 0 次。 [原生验证](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7056810905) [锁定复现](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7056860591) 作业 196640、196644。 [完整配对评估](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7057304798) 两项网格修复在同一张原版 KITTI 图上验证，CPU 仿射新增 CUDA 分配从 11,179,008 字节降到 0，最近邻 1,397,250 个 RGB 通道值中仅 1 个与原生不同，最大差 1。 [仿射实测](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7058258530) 使用归档的官方 prototype，在同一 RTX 4090 配方下，Jittor 候选与原生分别完成全 200 对 KITTI、100 次更新、10 个 Middlebury 场景评估。各自训练后 Jittor MAE 25.0958，原生 MAE 26.0063，Jittor CUDA 回退 0 次。保存的 checkpoint 经同次作业产物审计包含 99 个有限模型张量和 94 项优化器状态。修复 SequentialLR 后，原版训练入口在同一 200/10 配方重跑 100 次更新，checkpoint 直接用 weights_only=True 加载，99 个模型张量均有限。评估 MAE 25.0956、RMSE 29.2866，CUDA 回退 0 次。作业 196899。 [直接安全重载](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7058781773)作业 196725、196878、196892。原始 CREStereo 语料的 300,000 步仍待验。 [完整训练与 checkpoint 审计](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7058351250) 原生 Torch 独立加载同一份第 100 步 Jittor checkpoint，严格匹配全部 99 个张量，并评完同一 10 个场景。两边的汇总 MAE 与 RMSE 绝对差均为 0.0003。配对作业 196899、196951。 [同权重对拍](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7058808983) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：references/depth/stereo/train.py 导入 torchvision.models.optical_flow，而 jittor.models 只提供分类骨干（无 RAFT/光流模型），训练还需要 KITTI/ETH3D 立体数据集。 |

<a id="detection"></a>

## 目标检测

上游示例: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | Jittor 0ab80932e 复跑时，Faster R-CNN 缺少 RPN 所需的 torch._assert 和 Torchvision C++ NMS。加入 eager 断言、Smooth L1 beta 修复与实际执行的 Jittor NMS 诊断绑定后，原版入口在 RTX 4090 完成 250 个训练批并保存检查点。重载该检查点评估与训练零重合的 500 张 COCO 图像，AP 为 0.000，原生 Torchvision 对照相同，后端回退 0 次。作业 194607、194997、195002。 版本化权重加载候选用相同官方权重评估同一组 500 张 COCO 验证图像。Jittor 与原生 Torchvision 的 AP 均为 0.349、AP50 均为 0.552。RTX 4090 上使用诊断 NMS 绑定，后端回退为 0。作业 195052。 官方 COCO_V1 权重的完整评估覆盖 COCO val2017 全部 5,000 张图和 36,781 条标注。版本化检查点候选与原生的 bbox AP 均为 32.8%，AP50 分别为 52.5% 和 52.6%，12 项 AP/AR 的最大绝对差为 0.001。诊断绑定执行 9,993 次 CUDA NMS，Jittor 回退 0 次。作业 195970、195971。 [全量评估](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7052767592) 原版检测评估入口配合算子注册和版本化 state-dict 候选，使用官方 Faster R-CNN MobileNetV3 Large FPN 的 COCO_V1 权重、全部 5,000 张 COCO val2017 图像，在 RTX 4090 完成全量评估。Jittor 和原生对照的 AP 均为 0.328，12 项汇总精确率/召回率指标的最大绝对差为 0.001。Jittor 执行 9,993 次已注册 CUDA NMS，后端回退 0 次。作业 197493、195970。 [注册算子全量评估](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7076861493) 固定 Torchvision 0.29.2 搭配 Jittor 10ba0dd8，在 RTX 4090 对拍 ROIAlign 的两种 aligned 设置。前向与输入梯度最大绝对差为 1.20e-7 和 1.91e-6，CUDA 回退为 0。Jittor 执行 Torchvision 的 CUDA 张量实现。能力查询强制返回 False 后，两种设置均报缺少 C++ 扩展。作业步骤 199317.3、199317.5。 [ROIAlign 对拍](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7085374921) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：references/detection/train.py 导入 torchvision.models.detection 并依赖 pycocotools；检测架构不在 jittor.models 中，COCO 数据也未随仓库提供。 |

<a id="optical-flow"></a>

## 光流

上游示例: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 从不完整的 KITTI 2015 本地归档中通过 CRC 校验提取 75 张真实光流标签。候选解码器在集成提交 10ba0dd8 的 CPU 上与原生 Torchvision 的光流值和有效掩码逐项一致。作业 195121。原版完整数据的 RAFT 训练仍待验证。 |
| NVIDIA / CUDA | 阻塞 | 原版 RAFT-Large 用官方 C_T_V2 权重对拍 KITTI 2015 全部 200 个带标签场景，每场景在 RTX 4090 执行 24 次 flow 更新。InstanceNorm 默认值修复加 PyPNG 候选后，Jittor 像素 EPE 和 F1-all 为 4.8196 和 16.0791%，原生为 4.8001 和 16.0797%，Jittor 回退 0 次。PyPNG 与原生逐值匹配全部 200 张 16 位标签。先前的训练验证覆盖 8 个本地 KITTI 格式样本。作业 194581、196060、196075。 [对拍记录](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7051696057) [框架修复](https://github.com/Jittor/jittor/pull/18237) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：references/optical_flow/train.py 导入 torchvision.models.optical_flow（RAFT 等不在 jittor.models 中），训练需要 FlyingChairs/FlyingThings3D/Sintel/KITTI 数据。 |

<a id="segmentation"></a>

## 语义分割

上游示例: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 FCN-ResNet50 在单张 RTX 4090 上用锁定框架 f0e862552 加入 randint 参数和 Tensor.new 视图的两处修复，完成 1,464 张 Pascal VOC 训练图像（366 批）及 1,449 张验证图像。原生 Torchvision 复验同一模型张量，两侧均为 73.3% 像素准确率、3.5% mIoU，21 项类别 IoU 一致，20 个前景类的 IoU 为 0.0%。326 个模型张量和 164 个优化器动量张量均有限，Jittor 回退 0 次。原锁定版在 randint 的 size 参数处停止。作业 196066、196081、196109。 [锁定版与候选验证](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7051848375) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：references/segmentation 需要 pycocotools、torchvision.models.segmentation（不在 jittor.models 中）以及 COCO 数据。 |

<a id="similarity"></a>

## 相似度学习

上游示例: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | Jittor 0ab80932e 在 CUDA 的重合向量上产生 torch.cdist NaN 梯度。集成提交 10ba0dd8 的原版 ResNet-50 相似度脚本在 RTX 4090 上完成 FashionMNIST 一轮训练、评估和保存。损失和检查点中 320 个张量均为有限值，相似度准确率 93.423%，阈值 0.32，后端回退 0 次。作业 195113。 锁定 Jittor f0e862552 的原版示例先在读取 FashionMNIST 时因缺少 Tensor.ndimension() 停止，独立 CUDA 探针也复现了 cdist NaN 梯度。原生 Torch 在相同官方数据和固定源码上完成默认 10 轮，最终相似度准确率 97.207%，每轮保存的 320 个张量均有限。作业 196325、196327。 [锁定版复现](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7054275129) [原生十轮](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7054512414) 集成 Jittor 与原生 Torch 在 RTX 4090 重载同一个十轮原生 checkpoint，对 10,000 张测试图片的原版 test-only 给出相同的 97.207% 准确率与 0.63 阈值。全部 embedding 有限，最大绝对差 2.097e-4，Jittor 回退 0 次。作业 196377、196378。 [同权重重载对拍](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7054760972) 集成 Jittor 完成全部原版十轮，每轮 320 个保存张量有限。其末轮 checkpoint 在双方 RTX 4090 复验 10,000 张图，准确率均为 97.180%，阈值 0.62，embedding 最大绝对差 1.7244e-4，Jittor 回退 0 次。作业 196326、196438、196439。 [十轮训练](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7054977404) [Jittor checkpoint 对拍](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7055104817) 锁定源码加入已有的 ndimension 与重合点 cdist 修复后，也在 RTX 4090 完成原版十轮。最终准确率 96.982%，阈值 0.63，每轮保存的 320 个张量有限，回退 0 次。作业 196342。 [锁定版修复候选](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7055223553) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：训练一个 epoch 正常执行，但官方 evaluate() 对 10000×10000×128 嵌入做全量两两距离，ACL 申请 102.4 GB workspace 超过 64 GiB 显存（ACL status 207001）。 |

<a id="video-classification"></a>

## 视频分类

上游示例: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | Torchvision 0.29.2 的原版视频脚本通过 VideoClips 使用 TorchCodec。锁定 Jittor 在 torch.ops.load_library 加载 TorchCodec 扩展时失败。原生 PyTorch 配合 TorchCodec 0.17.0 与 FFmpeg 8 解码上游真实 MP4，并在 RTX 4090 完成一次 R3D-18 训练更新。完整评估需要 Kinetics-400 数据。作业 195772。 [验证记录](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7046678076) 两个上游视频的全部 635 帧经 TorchCodec 和 PyAV 解码后，RGB 和帧时间戳完全一致。官方 R3D-18 旧格式 checkpoint 转为 safetensors 后，122 个张量逐字节一致。使用这两个视频预处理后的输入和直接创建的 CUDA 叶张量，Jittor 10ba0dd8 与原生 PyTorch 完成两步。两步的前向、loss、62 个更新参数和 60 个运行缓冲区均在容差内，两步反向分别有 6 和 28 个张量超出容差，梯度最大绝对差为 5.27e-4，CUDA 回退为 0。独立 Conv3d 对照复现了输入经 from_numpy、unsqueeze、to(cuda) 和 requires_grad_ 后缺失梯度的问题。作业 199364、199383。 [解码、权重和对拍记录](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7086831476) 独立诊断从同一份首步更新后的 checkpoint 出发，在第二个真实视频片段上比较一次前向和反向。只读探针采集的 17 处 ReLU 共 5,117,952 个符号完全一致，logits、loss、输入梯度和全部 62 个参数梯度在容差内，CUDA 回退为 0。此前独立两步训练的梯度差异仍有记录。作业 199386。 [同 checkpoint 对拍](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7087000021) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：references/video_classification 需要 torchvision.models.video（不在 jittor.models 中）、Kinetics 视频数据与 torchvision.datasets.Kinetics/samplers；且该脚本在 import torch 之前 import torchvision，shim 的 torchvision 只有在 torch 初始化后才可见。 |
