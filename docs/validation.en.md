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
| NVIDIA / CUDA | Blocked | The pinned Jittor CUDA rerun failed while reading a training image. The compatibility layer rejected torch.empty(1).uniform_ in RandomResizedCrop as an in-place update on a grad-requiring leaf. On Jittor `0ab80932e` with the CrossEntropyLoss candidate, ResNet training reaches weight-decay parameter grouping and stops at missing torch.nn.LocalResponseNorm. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official references/classification/train.py: one epoch on a 2-class ImageFolder plus validation (Acc@1 50.0, Acc@5 100.0) |

Evidence: `example:classification:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="depth"></a>

## Depth estimation

Upstream example: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: references/depth/stereo/train.py builds the model from torchvision.prototype.models.depth.stereo.__dict__[args.model], but torchvision 0.29.2 no longer ships the prototype module (there is no torchvision/prototype in the installed package), so the reference cannot run at this pin; its datasets (CREStereo/Sintel stereo) also need manual provisioning. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/depth/stereo/train.py imports torchvision.models.optical_flow; jittor.models exposes classification backbones only (no RAFT/optical-flow models) and training needs the KITTI/ETH3D stereo datasets. |

<a id="detection"></a>

## Detection

Upstream example: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured with Jittor `0ab80932e` on an RTX 4090. Faster R-CNN calls torch._assert when constructing the RPN matcher. The compatibility frontend lacks this entry point. With the eager assertion candidate on `0ab80932e`, the RTX 4090 training reached RPN proposal filtering. Batched NMS stopped because the Torchvision C++ extension was unavailable. With the Smooth L1 beta candidate, Faster R-CNN completed at least 21 training batches on the 500-image local COCO set with finite values for all four reported losses. The epoch hit the 3,600-second limit. A rerun reuses the compiled cache. Slurm 194531 and 194607. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/detection/train.py imports torchvision.models.detection and pycocotools; detection architectures are not in jittor.models and COCO data is not provided. |

<a id="optical-flow"></a>

## Optical flow

Upstream example: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The official RAFT training initially stopped because the torchvision image extension could not read KITTI labels. A PyPNG reader preserving 16-bit RGB matched the native decoder on all eight labels. With that downstream candidate, Jittor 0ab80932e ran one RAFT-Large epoch with four updates and validation on all eight local KITTI-format pairs on RTX 4090. EPE was 6.5124, all 199 model tensors and the optimizer tensors were finite, and backend fallback was zero. Slurm 194581. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/optical_flow/train.py imports torchvision.models.optical_flow (RAFT and friends are not in jittor.models), and training needs FlyingChairs/FlyingThings3D/Sintel/KITTI data. |

<a id="segmentation"></a>

## Segmentation

Upstream example: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | With the Tensor.new fix on Jittor 0ab80932e, the unchanged FCN-ResNet50 segmentation script completed one Pascal VOC epoch (1,464 images and 366 batches) and evaluated all 1,449 validation images on an RTX 4090. Global pixel accuracy was 72.6% and mean IoU was 3.5%. Both checkpoints matched, all 326 model tensors and 164 optimizer momentum tensors were finite, and backend fallback was zero. The pinned framework remains unverified. Slurm 194601. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/segmentation needs pycocotools, torchvision.models.segmentation (not in jittor.models), and COCO data. |

<a id="similarity"></a>

## Similarity

Upstream example: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | On an RTX 4090 with Jittor `0ab80932e`, the FashionMNIST run reached evaluation after one epoch, with NaN training loss and a missing output directory at save time. A reduced CUDA run reproduced NaN torch.cdist gradients for coincident vectors. With the cdist coincident-gradient candidate and the output directory created, ResNet-50 completed one epoch, evaluation, and checkpoint saving on the same FashionMNIST data. The RTX 4090 run recorded finite training loss, 93.825% evaluation accuracy, and zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: one training epoch runs, but the official evaluate() materialises all 10000x10000x128 pairwise embedding distances; ACL requested a 102.4 GB workspace, beyond the 64 GiB device (ACL status 207001). |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: references/video_classification/train.py relies on torchvision's video decoding surface (torchvision.io.read_video / VideoReader), but torchvision.io in 0.29.2 no longer exports either (only the image helpers remain), and the Kinetics dataset needs a separate download; the reference cannot run at this pin. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: references/video_classification needs torchvision.models.video (not in jittor.models), Kinetics video data plus torchvision.datasets.Kinetics/samplers; the script also imports torchvision before torch, while the shim exposes torchvision only after torch initialises. |
