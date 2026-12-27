# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 121 passed, 0 skipped (`python tools/run_host_tests.py`). Host checks cover pins, task scope, unique task run IDs, source commits, devices and example paths in evidence, the upstream snapshot, backends for suites and official task tests, test selections and node IDs, provenance and packaging. Device support requires a separate run.

| Device | Result |
| --- | --- |
| CPU | Passed · Jittor `891c51320fe9` |
| NVIDIA / CUDA | Passed · Jittor `891c51320fe9` |
| AMD / ROCm | Unverified |
| Ascend | Passed (historical) · Jittor `f0e8625527aa` |

**Official suites / CPU**

- `smoke` · Passed · 2 collected, 2 passed, 0 failed, 0 errors, 0 skipped, pytest exit code 0 on AMD EPYC 9554 64-Core Processor (probe), device count 1, torchvision `4260301135e3`, Jittor `891c51320fe960ab6b63730878b4bcf42f0e8e3c`

**Official suites / NVIDIA / CUDA**

- `smoke` · Passed · 2 collected, 2 passed, 0 failed, 0 errors, 0 skipped, pytest exit code 0 on NVIDIA GeForce RTX 4090 (probe), device count 1, torchvision `4260301135e3`, Jittor `891c51320fe960ab6b63730878b4bcf42f0e8e3c`

**Official suites / Ascend**

- `smoke` · Passed (historical) · 2 collected, 2 passed, 0 failed, 0 errors, 0 skipped, pytest exit code 0 on Ascend 910B3 (probe), device count unrecorded, torchvision `4260301135e3`, Jittor `f0e8625527aa39b62280ba936ada1c791ac2158d`

<a id="classification"></a>

## Classification

Upstream example: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | official suite references/classification/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed (historical) | official references/classification/train.py: one epoch on a 2-class ImageFolder plus validation (Acc@1 50.0, Acc@5 100.0) |

See `classification:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

See `example:classification:ascend` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit `f0e8625527aa39b62280ba936ada1c791ac2158d`, device count unrecorded).

<a id="detection"></a>

## Detection

Upstream example: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | official suite references/detection/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official detection script on the previous Jittor version exited because the Faster R-CNN RPN matcher requires torch._assert. With synchronous execution on one Ascend 910B3, candidate f22015a061489625fe551161326456745aac3baa used real torchvision, Faster R-CNN ResNet-50 FPN v2, and the same synthetic COCO data to complete one training epoch, COCO evaluation, and checkpoint save. CPU fallback was zero and exit status was 0. The synthetic validation set yielded bbox AP of 0. |

See `detection:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

<a id="optical-flow"></a>

## Optical flow

Upstream example: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | official suite references/optical_flow/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official RAFT-Small script on the previous Jittor version stopped when KittiFlow read the first batch of 16-bit optical-flow PNGs because the torchvision image extension was unavailable. Candidate f22015a061489625fe551161326456745aac3baa completed one training epoch on one Ascend 910B3 with real torchvision and the same two synthetic KITTI samples. CPU fallback was zero and the exit status was 0. The sample RGB channel order was checked against native torchvision decoding. |

See `optical-flow:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

<a id="segmentation"></a>

## Segmentation

Upstream example: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | official suite references/segmentation/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official segmentation script exited with status 1 on the previous Jittor version because data augmentation called torch.randint with an unsupported size keyword. Candidate f22015a061489625fe551161326456745aac3baa completed one training and validation epoch on one Ascend 910B3 with real torchvision, DeepLabV3 ResNet-50, and the same synthetic COCO data. CPU fallback was zero and the exit status was 0. The isolated wheel installation from the same candidate also completed training and evaluation with a separate compilation cache and zero CPU fallback. The reported mean IoU was NaN because several classes were absent from the validation set. |

See `segmentation:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

<a id="similarity"></a>

## Similarity

Upstream example: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | official suite references/similarity/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The full evaluation rerun on the previous Jittor build exited while reading FashionMNIST because Tensor.ndimension was missing. An earlier device-side torch.cdist reproducer failed when it requested 102.4 GB of ACL workspace. Candidate commit 262357055e282b03cb80570a8b74dc3a8b34b217 uses matrix multiplication for Euclidean distances. The official script completed one FashionMNIST epoch, full test-set evaluation and checkpoint save on Ascend 910B3. With synchronous execution and backend_fallback=error, it exited with status 0 and reported 93.478% accuracy at threshold 0.33. Using that checkpoint, candidate f22015a061489625fe551161326456745aac3baa repeated the full test-set evaluation on one Ascend 910B3 with zero CPU fallback and reproduced 93.478% accuracy at threshold 0.33. |

See `similarity:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

<a id="depth"></a>

## Depth estimation

Upstream example: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: references/depth/stereo/train.py builds the model from torchvision.prototype.models.depth.stereo.__dict__[args.model], but torchvision 0.29.2 no longer ships the prototype module (there is no torchvision/prototype in the installed package), so the reference cannot run at this pin; its datasets (CREStereo/Sintel stereo) also need manual provisioning. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On the previous Jittor Ascend runtime, the pinned references/depth/stereo/train.py --help raises ModuleNotFoundError while importing torchvision.prototype.models.depth.stereo. The full upstream source tree at 4260301135e34180d865426765487113f84e7707 lacks torchvision/prototype, so the script stops before loading stereo data. The stereo README at that pin identifies 8b6ba92ce5c48d6db596f6d415a90c128bc5f77b as the last commit with prototype. Its module entry point exports RAFT-Stereo and CREStereo. The model implementations are absent from the pinned source. |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: references/video_classification/train.py relies on torchvision's video decoding surface (torchvision.io.read_video / VideoReader), but torchvision.io in 0.29.2 no longer exports either (only the image helpers remain), and the Kinetics dataset needs a separate download; the reference cannot run at this pin. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The pinned upstream video reference directory lacks utils. After adding the classification reference directory from the same commit to the import path, the previous Jittor run exited with status 1 while reading synthetic Kinetics clips because TorchCodec was missing. Candidate commit f22015a061489625fe551161326456745aac3baa completed the rerun on one Ascend 910B3. The pinned upstream script requires TorchCodec when loading Kinetics, and TorchCodec is absent locally. With PyAV decoding five classes of synthetic clips, a matching five-class head and a single-process reduction helper, R(2+1)D-18 completed one training and validation epoch with backend fallback forbidden and exit code 0. The original TorchCodec and Kinetics workflow remains unverified. |
