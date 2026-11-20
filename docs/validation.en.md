# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Passed |

**Official suites / Ascend**

- `smoke`: 2 collected, 2 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `4260301135e3`

<a id="classification"></a>

## Classification

Upstream example: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite references/classification/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | official references/classification/train.py: one epoch on a 2-class ImageFolder plus validation (Acc@1 50.0, Acc@5 100.0) |

See `classification:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:classification:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="detection"></a>

## Detection

Upstream example: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite references/detection/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Ascend validation on the pinned Jittor version remains blocked. A follow-up compatibility candidate completed one training and evaluation epoch with real torchvision, Faster R-CNN ResNet-50 FPN v2, and synthetic COCO data with exit code 0. ACL recorded three reindex/void fallbacks to CPU on that run. A later strict-mode retry hit SIGSEGV during the second batch. With asynchronous execution disabled, one training and evaluation epoch completed with exit status 0. A follow-up candidate with device-side NMS and native CANN ROI Align again completed a training and COCO evaluation epoch with backend_fallback=error and exit status 0. Comparisons with CPU torchvision covered NMS, ROI Align output, and its input gradient. The isolated wheel build from local commit 4a164588060f50aac58de67d94fa006a259228cf reproduced the zero-fallback run. Validation on the pinned version is pending. |

See `detection:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="optical-flow"></a>

## Optical flow

Upstream example: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite references/optical_flow/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Ascend validation on the pinned Jittor version remains blocked. A follow-up compatibility candidate loaded two synthetic samples through real torchvision KittiFlow and handled torch.mean with tuple dimensions and keepdim. Targeted CPU and Ascend checks passed for feature slicing and randint fixes. The concat allocation fix passed the CPU coordinate grid reproducer under explicit ACL placement. ACL 2-D grid sampling and bilinear upsampling passed forward and backward comparisons against native torch_npu. On the candidate worktree, official RAFT-Small completed one epoch over two synthetic KITTI samples with RGB channel order verified against native torchvision and with backend_fallback=error and exit status 0. The isolated wheel build from local commit 4a164588060f50aac58de67d94fa006a259228cf reproduced the zero-fallback run. Validation on the pinned version is pending. |

See `optical-flow:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="segmentation"></a>

## Segmentation

Upstream example: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite references/segmentation/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Ascend validation on the pinned Jittor version remains blocked. The candidate worktree completed one training and validation epoch with real torchvision, DeepLabV3 ResNet-50, and synthetic COCO data. After switching ACL diagonal extraction to device-side gather, the run used backend_fallback=error and exited with status 0. Mean IoU was NaN because several classes were absent from the synthetic validation set. The isolated wheel build from local candidate 4a164588060f50aac58de67d94fa006a259228cf also completed training and validation with zero fallback. Validation on the pinned framework is pending. With the async release ordering fix in candidate b9d550b0d, the official script completed one training epoch and validation on Ascend 910B3 with zero backend fallback. |

See `segmentation:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="similarity"></a>

## Similarity

Upstream example: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite references/similarity/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Evaluation on the pinned Jittor build fails when torch.cdist requests 102.4 GB of ACL workspace. Candidate commit 262357055e282b03cb80570a8b74dc3a8b34b217 uses matrix multiplication for Euclidean distances. The official script completed one FashionMNIST epoch, full test-set evaluation and checkpoint save on Ascend 910B3. With synchronous execution and backend_fallback=error, it exited with status 0 and reported 93.478% accuracy at threshold 0.33. Validation on the pinned build is pending. |

See `similarity:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="depth"></a>

## Depth estimation

Upstream example: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: references/depth/stereo/train.py builds the model from torchvision.prototype.models.depth.stereo.__dict__[args.model], but torchvision 0.29.2 no longer ships the prototype module (there is no torchvision/prototype in the installed package), so the reference cannot run at this pin; its datasets (CREStereo/Sintel stereo) also need manual provisioning. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On the Ascend candidate runtime, the pinned references/depth/stereo/train.py --help raises ModuleNotFoundError while importing torchvision.prototype.models.depth.stereo. The installed torchvision 0.29.2 lacks that package, so the script stops before loading stereo data. |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: references/video_classification/train.py relies on torchvision's video decoding surface (torchvision.io.read_video / VideoReader), but torchvision.io in 0.29.2 no longer exports either (only the image helpers remain), and the Kinetics dataset needs a separate download; the reference cannot run at this pin. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Ascend validation on the pinned Jittor version remains blocked. Candidate commit a4251b50119f7766535d0554450b19cf2f0f07f3 runs Conv3d on device, with forward and both gradients verified. The pinned upstream script requires TorchCodec when loading Kinetics, and TorchCodec is absent locally. With PyAV decoding five classes of synthetic clips, a matching five-class head and a single-process reduction helper, R(2+1)D-18 completed one training and validation epoch with backend fallback forbidden and exit code 0. The original TorchCodec and Kinetics workflow remains unverified. |
