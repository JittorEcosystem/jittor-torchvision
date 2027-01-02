# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 121 passed, 0 skipped (`python tools/run_host_tests.py`). Host checks cover pins, task scope, unique task run IDs, source commits, devices and example paths in evidence, the upstream snapshot, backends for suites and official task tests, test selections and node IDs, provenance and packaging. Device support requires a separate run.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Passed · Jittor `f0e8625527aa` |

**Official suites / Ascend**

- `smoke` · Passed · 2 collected, 2 passed, 0 failed, 0 errors, 0 skipped, pytest exit code 0 on Ascend 910B3 (probe), torchvision `4260301135e3`, Jittor `f0e8625527aa39b62280ba936ada1c791ac2158d`

<a id="classification"></a>

## Classification

Upstream example: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | Historical pass covers the official suite references/classification/train.py. Candidate re-verification on 2027-01-02 (Jittor/jittor master@4498ab1fd6893b40d0af588facd1630d68eaec11 plus unmerged PR #19599 on one NVIDIA GeForce RTX 4090, strict FP32, TF32 off, backend_fallback=error, under concurrent external GPU load): unmodified references/classification/train.py (resnet18, 10-class synthetic ImageFolder, 1 train+val epoch) exited 0 with Acc@1 10.000, Acc@5 50.000 matching native PyTorch 2.11.0+cu128 and 0 fallbacks. Strict L2/L3 3-step parity (B=32, 224x224): ResNet-18 (lr=1e-2) step-0 loss |d|=4.77e-7, logits max_abs=1.73e-6 (torch.compile control 2.26e-6), 62 dW min_cos=0.99999, eval top5_exact=True, steady train 30.62 ms (1045.1 img/s) vs native eager 37.59 ms / compile 41.51 ms (1.228x), eval 7.36 ms vs 8.71 ms / 9.50 ms (1.183x); ResNet-50 (lr=1e-4) step-0 loss |d|=4.77e-7, logits max_abs=2.93e-5 (compile control 4.96e-5), 161 dW min_cos=0.99975, step-2 logits max_abs=2.53e-1 (compile control 2.64e-1), steady train 99.74 ms (320.8 img/s) vs eager 128.70 ms / compile 139.92 ms (1.290x), eval 20.89 ms vs 32.72 ms / 33.25 ms (1.566x). Status remains historical pass until core PR #19599 merges and compatibility.json advances. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | official references/classification/train.py: one epoch on a 2-class ImageFolder plus validation (Acc@1 50.0, Acc@5 100.0) |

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
| Ascend | Blocked | The official detection script on the pinned version exited because the Faster R-CNN RPN matcher requires torch._assert. With synchronous execution on one Ascend 910B3, candidate f22015a061489625fe551161326456745aac3baa used real torchvision, Faster R-CNN ResNet-50 FPN v2, and the same synthetic COCO data to complete one training epoch, COCO evaluation, and checkpoint save. CPU fallback was zero and exit status was 0. The synthetic validation set yielded bbox AP of 0. |

See `detection:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

<a id="optical-flow"></a>

## Optical flow

Upstream example: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | official suite references/optical_flow/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official RAFT-Small script on the pinned Jittor version stopped when KittiFlow read the first batch of 16-bit optical-flow PNGs because the torchvision image extension was unavailable. Candidate f22015a061489625fe551161326456745aac3baa completed one training epoch on one Ascend 910B3 with real torchvision and the same two synthetic KITTI samples. CPU fallback was zero and the exit status was 0. The sample RGB channel order was checked against native torchvision decoding. |

See `optical-flow:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

<a id="segmentation"></a>

## Segmentation

Upstream example: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | official suite references/segmentation/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official segmentation script exited with status 1 on the pinned Jittor version because data augmentation called torch.randint with an unsupported size keyword. Candidate f22015a061489625fe551161326456745aac3baa completed one training and validation epoch on one Ascend 910B3 with real torchvision, DeepLabV3 ResNet-50, and the same synthetic COCO data. CPU fallback was zero and the exit status was 0. The isolated wheel installation from the same candidate also completed training and evaluation with a separate compilation cache and zero CPU fallback. The reported mean IoU was NaN because several classes were absent from the validation set. |

See `segmentation:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

<a id="similarity"></a>

## Similarity

Upstream example: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed (historical) | official suite references/similarity/train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The full evaluation rerun on the pinned build exited while reading FashionMNIST because Tensor.ndimension was missing. An earlier device-side torch.cdist reproducer failed when it requested 102.4 GB of ACL workspace. Candidate commit 262357055e282b03cb80570a8b74dc3a8b34b217 uses matrix multiplication for Euclidean distances. The official script completed one FashionMNIST epoch, full test-set evaluation and checkpoint save on Ascend 910B3. With synchronous execution and backend_fallback=error, it exited with status 0 and reported 93.478% accuracy at threshold 0.33. Using that checkpoint, candidate f22015a061489625fe551161326456745aac3baa repeated the full test-set evaluation on one Ascend 910B3 with zero CPU fallback and reproduced 93.478% accuracy at threshold 0.33. |

See `similarity:cuda` in [support/results.json](../support/results.json) (torchvision `4260301135e34180d865426765487113f84e7707`, Jittor commit unrecorded, device count unrecorded).

<a id="depth"></a>

## Depth estimation

Upstream example: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | On 2026-12-27, an independent native PyTorch 2.11.0+cu128 / torchvision 0.26.0+cu128 run on an NVIDIA GeForce RTX 4090 rechecked the pinned upstream commit 4260301135e34180d865426765487113f84e7707. `references/depth/stereo/train.py --help` exits with code 1 at line 11 while importing torchvision.prototype.models.depth.stereo, raising ModuleNotFoundError. A SHA-256 inventory of the complete pinned source tree contains neither a torchvision/prototype directory nor tracked files below it, so execution stops before the model, data, CUDA operators, or gradients are reached. This is an upstream reference/source mismatch and is independent of the Jittor backend. No valid L2/L3 parity, training trajectory, or steady-state timing can therefore be recorded in this round. CREStereo/Sintel data also still require manual provisioning. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On the pinned Jittor Ascend runtime, the pinned references/depth/stereo/train.py --help raises ModuleNotFoundError while importing torchvision.prototype.models.depth.stereo. The full upstream source tree at 4260301135e34180d865426765487113f84e7707 lacks torchvision/prototype, so the script stops before loading stereo data. The stereo README at that pin identifies 8b6ba92ce5c48d6db596f6d415a90c128bc5f77b as the last commit with prototype. Its module entry point exports RAFT-Stereo and CREStereo. The model implementations are absent from the pinned source. |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Rechecked on 2027-01-02 on one NVIDIA GeForce RTX 4090 against pinned upstream commit 4260301135e34180d865426765487113f84e7707: at this pin, VideoClips already uses torchcodec.decoders.VideoDecoder (not the removed torchvision.io.read_video), and native PyTorch 2.11.0+cu128 with torchcodec 0.11.1+cpu runs unmodified references/video_classification/train.py end to end. Three core/compat blockers were reproduced on Jittor/jittor master@4498ab1fd6893b40d0af588facd1630d68eaec11 and fixed in open unmerged PRs: Jittor/jittor#19598 (PyAV-backed torchcodec.decoders.VideoDecoder stub), Jittor/jittor#19599 (register torchvision::nms/qnms on torch.ops), and Jittor/jittor#19602 (fix torch.tensor(existing_tensor) multi-element validation regression), plus performance PR Jittor/jittor#19608 (extend fused CUDA BatchNorm to 3D/5D tensors). Candidate verification with those unmerged PRs (strict FP32, TF32 off, backend_fallback=error, 0 fallbacks, under concurrent external GPU load): unmodified references/video_classification/train.py (r2plus1d_18, 400-class synthetic Kinetics layout, clip-len=8, batch-size=16, 1 train+val epoch + checkpoint save) exited 0 in 0:00:26 (native 0:00:26); video decode and transform matched native torchcodec 0.11.1+cpu bit-for-bit (exact metadata, raw uint8 max_abs=0, FP32 max_abs=0.0, cos=1.0); r2plus1d_18 strict L2/L3 3-step parity (B=4, T=8, 112x112, lr=1e-4) yielded step-0 loss |d|=4.77e-7, logits max_abs=5.33e-6 (cos=1.0), 113 dW min_cos=0.99985, dx cos=0.99991, step-2 logits max_abs=5.14e-2 (tighter than torch.compile control 6.29e-2), eval top5_exact=True; steady-state timing (B=8, T=8, 112x112) measured native eager 87.62 ms/step (eval 24.67 ms), compile 84.43 ms (eval 22.72 ms), Jittor base 173.83 ms (eval 38.49 ms), and paired within-process A/B with PR #19608 reduced Jittor train latency from 174.18 ms to 143.06 ms (-17.9% / 1.218x). Status remains blocked until those core PRs merge into Jittor/jittor:master, compatibility.json advances, and full Kinetics provisioning is completed. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The pinned upstream video reference directory lacks utils. After adding the classification reference directory from the same commit to the import path, the pinned Jittor run exited with status 1 while reading synthetic Kinetics clips because TorchCodec was missing. Candidate commit f22015a061489625fe551161326456745aac3baa completed the rerun on one Ascend 910B3. The pinned upstream script requires TorchCodec when loading Kinetics, and TorchCodec is absent locally. With PyAV decoding five classes of synthetic clips, a matching five-class head and a single-process reduction helper, R(2+1)D-18 completed one training and validation epoch with backend fallback forbidden and exit code 0. The original TorchCodec and Kinetics workflow remains unverified. |
