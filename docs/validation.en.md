# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Verified |

**Official suites / Ascend**

- `smoke`: 2 collected, 2 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `4260301135e3`

<a id="classification"></a>

## Classification

Upstream example: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The locked framework rejected the in-place uniform_ from RandomResizedCrop on a leaf tensor. Jittor 10ba0dd82 with LocalResponseNorm ran the stock ResNet-18 classification script on an RTX 4090 and trained on all 50,000 CIFAR-10 images. Jittor and native Torchvision reloaded the same model tensors and evaluated all 10,000 test images at Top-1 44.60% and Top-5 92.02%. Forty matched IEEE FP32 inputs gave identical preprocessing and a maximum logit difference of 2.62e-6. Jittor recorded zero backend fallbacks. Slurm 195635, 195656, 195665 and 195670. [Validation evidence](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7044911050) The empty factory leaf fix exposed the missing randint(size=...) signature in the stock crop on the locked source. Adding the existing signature fix let the stock ResNet-18 take three steps per runtime on RTX 4090 with identical initial state and 150 CIFAR-10 images. All three prepared batches matched elementwise. The first logits and loss met tolerance, with 8,192 gradient elements and 35 updated parameter elements outside tolerance. The third loss differed by 0.02925, with zero CUDA fallbacks. Jobs 199004 and 199008. [Three-step comparison](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7080142753) Current integrated Jittor stopped at missing LocalResponseNorm during the stock optimizer setup. With the implementation from #18218 it repeated the same 150 images and three steps in FP32 FMA on RTX 4090. Prepared inputs matched elementwise, as did the isolated MaxPool tie values, indices and gradients. The first gradient comparison had 8,190 elements outside tolerance and the third loss differed by 0.030008. CUDA recorded zero fallbacks. Jobs 199069 and 199072. [Integrated replay](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7081440751) The first-step trace found one pre-ReLU value crossing zero after the layer3.1 residual addition (+7.27e-6 in native and -2.98e-7 in Jittor). The gate introduced the only out-of-tolerance gradient among the eight activation checkpoints, with an absolute error of 1.66e-5. Isolated CUDA replay matched exactly on shared operands and reproduced masking one gradient when replacing that single activation. Jobs 199102 and 199105. [First-step trace and replay](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7081679128) With the real first batch, residual addition matched the local operands exactly. Switching the effective Jittor cuDNN benchmark setting from its timed default to explicit False eliminated all 17 out-of-tolerance values in the captured conv2 forward replay. The isolated input and weight gradients met tolerance in both settings. Three whole-network steps with False in both runtimes still had 1,741,013 first-step gradient elements outside tolerance, with no CUDA fallbacks. Jobs 199110, 199123, 199133 and 199154. [Forward replay](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7082029280) [Three-step control and backward](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7082302657) With benchmarking explicitly disabled, the first-step trace found a sign change in one preactivation after the layer4.0 residual addition (-1.25e-6 in native, +7.03e-6 in Jittor). The gradient difference after the gate was 2.75e-4. All four layer4.1 gradient checkpoints met tolerance. Replaying the four ReLU calls with shared inputs and cotangents matched both forward and backward elementwise. No CUDA fallbacks. Job 199185. [Layer4 trace](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7082638282) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official references/classification/train.py: one epoch on a 2-class ImageFolder plus validation (Acc@1 50.0, Acc@5 100.0) |

Evidence: `example:classification:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="depth"></a>

## Depth estimation

Upstream example: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Torchvision 0.29.2's stock stereo/train.py fails while importing torchvision.prototype. Locked Jittor and native PyTorch reproduced the same error on an RTX 4090 node. The full training run also requires stereo data. Slurm 195772. [Validation evidence](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7046678076) The RAFT-Stereo model module was loaded from 4252acbe, immediately before upstream removed the prototype, while retaining the current pinned cascade evaluation entry and official SceneFlow weights. Native Torch evaluated all 200 labeled KITTI 2015 pairs using single-rank torchrun on RTX 4090, at 384×512 and ten recurrent updates per pair. MAE was 20.2551. The first direct launch evaluated the pairs and then reached a final reduction without a process group. Jobs 196627 and 196633. With the same archived model, locked Jittor reached strict checkpoint loading and then reported missing keys from the InstanceNorm affine default. Job 196628. The InstanceNorm-only build then reached host-image preprocessing and failed in CPU resize when CUDA index tensors were mixed in. With input-device resize also fixed, the candidate completed all 200 pairs on RTX 4090 at ten recurrent updates each, with MAE 20.25398 and RMSE 22.93700. Native Torch measured 20.25514 and 22.93867. Jittor recorded zero CUDA fallback attempts. [Native evidence](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7056810905) [Lock reproduction](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7056860591) Jobs 196640 and 196644. [Full paired evaluation](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7057304798) On the same original KITTI image, both grid fixes reduced added CUDA allocation in CPU affine from 11,179,008 bytes to zero. Nearest matched all but one of 1,397,250 RGB values, with maximum absolute error 1. [Affine evidence](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7058258530) With the official archived prototype and the same RTX 4090 profile, Jittor and native Torch each completed all 200 KITTI pairs, 100 updates, and all 10 Middlebury validation scenes. In independent training runs, Jittor reached MAE 25.0958 and native Torch 26.0063, with zero Jittor CUDA fallback attempts. Auditing the checkpoint produced by the recorded job found all 99 model tensors finite and 94 optimizer state entries.  With SequentialLR fixed, the stock CLI reran 100 updates with the same 200/10 profile and directly loaded its new checkpoint with weights_only=True. All 99 model tensors were finite. Evaluation MAE was 25.0956 and RMSE 29.2866, with zero CUDA fallbacks. Job 196899. [Direct weights-only reload](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7058781773) Jobs 196725, 196878, and 196892. The default CREStereo corpus and 300,000-update schedule remain unverified. [Complete training and checkpoint audit](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7058351250) Native Torch independently loaded all 99 tensors from the same step-100 Jittor checkpoint and evaluated all 10 identical scenes. The absolute aggregate MAE and RMSE differences were both 0.0003. Paired jobs 196899 and 196951. [Same-checkpoint comparison](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7058808983) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/depth/stereo/train.py imports torchvision.models.optical_flow; jittor.models exposes classification backbones only (no RAFT/optical-flow models) and training needs the KITTI/ETH3D stereo datasets. |

<a id="detection"></a>

## Detection

Upstream example: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | On Jittor 0ab80932e, Faster R-CNN required torch._assert and the Torchvision C++ NMS operator. With the eager assertion and Smooth L1 beta changes and a diagnostic Jittor NMS binding, the stock entry completed 250 training batches and saved its checkpoint on RTX 4090. The reloaded checkpoint evaluated 500 COCO images disjoint from training, with AP 0.000 matching the native Torchvision control and zero backend fallbacks. Slurm jobs 194607, 194997 and 195002. The versioned state-dict candidate used the same published checkpoint as native Torchvision to evaluate the 500-image COCO holdout. Both runs reported AP 0.349 and AP50 0.552. The RTX 4090 replay used the audited NMS binding and recorded zero backend fallbacks. Slurm 195052. The full official COCO_V1 evaluation covered all 5,000 COCO val2017 images and 36,781 annotations. The versioned-checkpoint candidate and native PyTorch both reported 32.8% bbox AP, with AP50 of 52.5% and 52.6%, respectively. The maximum absolute difference over 12 AP/AR metrics was 0.001. The diagnostic binding performed 9,993 CUDA NMS calls and Jittor recorded zero fallbacks. Jobs 195970 and 195971. [Full evaluation](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7052767592) The stock detection evaluator completed all 5,000 COCO val2017 images on RTX 4090 with the published Faster R-CNN MobileNetV3 Large FPN COCO_V1 weights, the registered NMS candidate and the versioned state-dict candidate. Jittor and native Torch both reported AP 0.328. The maximum absolute difference across all 12 aggregate precision and recall metrics was 0.001. Jittor made 9,993 registered CUDA NMS calls with zero backend fallbacks. Jobs 197493 and 195970. [Full registered-operator evaluation](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7076861493) With pinned Torchvision 0.29.2 and Jittor 10ba0dd8, both ROIAlign alignment settings were compared on RTX 4090. Forward and input-gradient differences were at most 1.20e-7 and 1.91e-6, with zero backend fallback attempts. Jittor used Torchvision's CUDA tensor implementation. Forcing the compile capability query to return False made both settings stop at the missing C++ extension. Steps 199317.3 and 199317.5. [ROIAlign comparison](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7085374921) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/detection/train.py imports torchvision.models.detection and pycocotools; detection architectures are not in jittor.models and COCO data is not provided. |

<a id="optical-flow"></a>

## Optical flow

Upstream example: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | CRC checks recovered 75 real KITTI 2015 flow labels from the incomplete local archive. On CPU, the decoder candidate with integrated Jittor 10ba0dd8 matched native Torchvision's flow values and masks exactly. Slurm job 195121. RAFT training with the complete official data remains unverified. |
| NVIDIA / CUDA | Blocked | Stock RAFT-Large used the official C_T_V2 weights to evaluate all 200 labeled KITTI 2015 scenes with 24 flow updates per scene on an RTX 4090. With the InstanceNorm default fix and the PyPNG candidate, Jittor pixel EPE and F1-all were 4.8196 and 16.0791%, versus 4.8001 and 16.0797% on native PyTorch. Jittor recorded zero backend fallback attempts. PyPNG matched native decoding on all 200 16-bit labels. The earlier training verification covered eight local KITTI-format examples. Jobs 194581, 196060, and 196075. [Paired results](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7051696057) [Framework fix](https://github.com/Jittor/jittor/pull/18237) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/optical_flow/train.py imports torchvision.models.optical_flow (RAFT and friends are not in jittor.models), and training needs FlyingChairs/FlyingThings3D/Sintel/KITTI data. |

<a id="segmentation"></a>

## Segmentation

Upstream example: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Stock FCN-ResNet50 used the f0e862552 lock plus the randint argument and Tensor.new view fixes on one RTX 4090, covering 1,464 Pascal VOC training images in 366 batches and 1,449 validation images. Native Torchvision replayed the same model tensors. Both reported 73.3% pixel accuracy and 3.5% mIoU. All 21 category IoUs matched, with 0.0% IoU for each of the 20 foreground classes. All 326 model tensors and 164 optimizer momentum tensors were finite. Jittor recorded zero fallbacks. The stock lock stopped at the randint size keyword. Jobs 196066, 196081, and 196109. [Locked and candidate runs](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7051848375) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/segmentation needs pycocotools, torchvision.models.segmentation (not in jittor.models), and COCO data. |

<a id="similarity"></a>

## Similarity

Upstream example: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | On Jittor 0ab80932e, CUDA torch.cdist produced NaN gradients for coincident vectors. The unchanged ResNet-50 similarity reference on integrated Jittor 10ba0dd8 completed one FashionMNIST epoch, evaluation and checkpoint saving on an RTX 4090. Loss reports and all 320 checkpoint tensors were finite. Similarity accuracy was 93.423% at threshold 0.32 with zero backend fallback attempts. Slurm job 195113. The stock example on the exact f0e862552 lock stopped while reading FashionMNIST because Tensor.ndimension() is missing. A separate CUDA probe reproduced the cdist NaN gradients on the same lock. Native Torch completed the ten default epochs on the original data and pinned sources, reaching 97.207% similarity accuracy. All 320 tensors in every saved checkpoint were finite. Jobs 196325 and 196327. [Lock reproduction](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7054275129) [Ten native epochs](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7054512414) Integrated Jittor and native Torch replayed the same tenth-epoch native checkpoint on an RTX 4090. The stock test-only script evaluated all 10,000 images and returned 97.207% accuracy and threshold 0.63 on both. All embeddings were finite, with maximum absolute difference 2.097e-4 and zero Jittor CUDA fallbacks. Jobs 196377 and 196378. [Paired checkpoint replay](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7054760972) Integrated Jittor completed all ten stock epochs with 320 finite saved tensors in every checkpoint. Both RTX 4090 runtimes evaluated 10,000 images from its tenth-epoch checkpoint and matched at 97.180% accuracy and threshold 0.62. The maximum absolute embedding difference was 1.7244e-4 with zero Jittor fallback attempts. Jobs 196326, 196438, and 196439. [Ten Jittor epochs](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7054977404) [Jittor checkpoint replay](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7055104817) The exact framework source lock plus the existing ndimension and coincident-point cdist fixes also completed ten stock epochs on one RTX 4090. Final accuracy was 96.982% at threshold 0.63. All 320 tensors saved per epoch were finite, with zero fallbacks. Job 196342. [Lock repair candidate](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7055223553) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: one training epoch runs, but the official evaluate() materialises all 10000x10000x128 pairwise embedding distances; ACL requested a 102.4 GB workspace, beyond the 64 GiB device (ACL status 207001). |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Torchvision 0.29.2's original video script uses TorchCodec through VideoClips. Locked Jittor stops when torch.ops.load_library loads the TorchCodec extension. With TorchCodec 0.17.0 and FFmpeg 8, native PyTorch decoded real upstream MP4s and completed one R3D-18 training update on an RTX 4090. Full evaluation requires Kinetics-400. Slurm 195772. [Validation evidence](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7046678076) TorchCodec and PyAV produced identical RGB values and timestamps for all 635 frames of the two upstream videos. Safe conversion of the official legacy R3D-18 checkpoint preserved all 122 tensors byte for byte. With the prepared real clips and inputs constructed directly as CUDA leaves, native PyTorch and Jittor 10ba0dd8 completed two updates. Both forwards, losses, all 62 updated parameters and all 60 running buffers met tolerance. Six gradient tensors were outside tolerance at step one and 28 at step two. The maximum gradient difference was 5.27e-4, with zero CUDA fallbacks. The standalone Conv3d comparison reproduced missing input-gradient accumulation after from_numpy, unsqueeze, to(cuda) and requires_grad_. Jobs 199364 and 199383. [Decoder, weights, and parity evidence](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7086831476) A separate instrumented forward and backward comparison used the same checkpoint after one native update and the second real clip. All 5,117,952 signs across 17 ReLU sites matched, and logits, loss, input gradient and all 62 parameter gradients met tolerance with zero CUDA fallbacks. The independent two-step gradient deviations remain recorded. Job 199386. [Shared-checkpoint comparison](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7087000021) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/video_classification needs torchvision.models.video (not in jittor.models), Kinetics video data plus torchvision.datasets.Kinetics/samplers; the script also imports torchvision before torch, while the shim exposes torchvision only after torch initialises. |
