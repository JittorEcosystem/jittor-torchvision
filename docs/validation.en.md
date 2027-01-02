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
| NVIDIA / CUDA | Passed (historical) | Historical pass covers the official suite references/classification/train.py. Re-verified on 2027-01-02 on one exclusive zero-contention NVIDIA GeForce RTX 4090 using unpatched merged Jittor/jittor master@e9c108ef8cd256461451d62d361b5b8f4b03cc4d (strict FP32, TF32 off, backend_fallback=error, 0 fallbacks): unmodified references/classification/train.py (resnet18, 10-class synthetic ImageFolder, 1 train+val epoch) exited 0 with Acc@1 10.000, Acc@5 50.000. Strict L2/L3 3-step parity and exclusive steady-state speed (B=32, 224x224, cudnn.deterministic=False on both for fair speed): ResNet-18 step-0 loss |d|=0.0, logits max_abs=2.98e-6 (torch.compile control 3.25e-6), 62 dW min_cos=0.99998, eval cos=0.999995, steady train 14.03 ms (2280.3 img/s) vs native eager 14.73 ms / compile 16.39 ms (1.050x / 1.168x), eval 3.35 ms (9565.1 img/s) vs 3.88 ms / 4.23 ms (1.159x / 1.265x); ResNet-50 step-0 loss |d|=1.43e-6, logits max_abs=3.74e-5 (compile control 5.61e-5), 161 dW min_cos=0.99974, steady train 44.86 ms (713.3 img/s) vs eager 50.59 ms / compile 53.59 ms (1.128x / 1.195x), eval 9.97 ms (3210.4 img/s) vs 14.20 ms / 15.19 ms (1.425x / 1.524x). Status remains historical pass until compatibility.json advances. |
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
| NVIDIA / CUDA | Passed (historical) | Historical pass covers the official suite references/detection/train.py. Rechecked on 2027-01-02 on one exclusive zero-contention NVIDIA GeForce RTX 4090: on unpatched Jittor/jittor master@e9c108ef8, pure-Python upstream torchvision@42603011 fails in _assert_has_ops() inside torchvision.ops.{boxes,roi_align} because compiled _C_stable is absent. Two core PRs were opened (unmerged): Jittor/jittor#19687 (publish torchvision::{roi_align,qroi_align,deform_conv2d} on torch.ops and register module_patcher routes for pure-Python torchvision.ops.{boxes,roi_align,deform_conv} when _has_ops() is False) and Jittor/jittor#19693 (fused CUDA RoI Align training forward/backward). Candidate verification (strict FP32, TF32 off, backend_fallback=error, 0 fallbacks): unmodified references/detection/train.py completed 1 synthetic COCO train epoch, COCO bbox/segm evaluation, and checkpoint save (exit 0) for both fasterrcnn_resnet50_fpn_v2 and maskrcnn_resnet50_fpn_v2. Strict L2/L3 parity (B=2, deterministic sampler): fasterrcnn step-0 loss_objectness |d|=2.38e-7, loss_rpn_box_reg |d|=1.65e-7, loss_box_reg |d|=3.61e-8, loss_classifier |d|=2.51e-4, 209 dW min_cos=0.9824, low-threshold (0.005) eval 100/100 exact labels, boxes max_abs=2.11e-3 px, scores max_abs=1.50e-5; maskrcnn step-0 total_loss |d|=4.77e-6 (loss_mask |d|=5.30e-6), 225 dW min_cos=0.9881, low-threshold eval 100/100 exact labels, masks cos>=0.999998. Exclusive steady-state speed (B=2): fasterrcnn eval 42.41 ms (47.2 img/s) vs native eager 44.26 ms / compile 45.64 ms (1.044x / 1.076x), train 147.65 ms improved in paired A/B with PR #19693 from 149.52 ms to 140.28 ms (14.3 img/s, -6.2% / 1.066x; vs native eager 135.59 ms / compile 230.98 ms); maskrcnn eval 46.55 ms (native 45.61 / 46.44 ms), warm steady train improved with PR #19693 from 157.35-158.63 ms to 146.29 ms (13.7 img/s, -7.1% / 1.076x while eliminating dynamic composite grid_size recompiles; vs native eager 140.24 ms / compile 236.95 ms). Status remains historical pass until core PRs #19687 and #19693 merge and compatibility.json advances. |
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
| NVIDIA / CUDA | Blocked | On 2026-12-27, an independent native PyTorch 2.11.0+cu128 / torchvision 0.26.0+cu128 run on an NVIDIA GeForce RTX 4090 rechecked the pinned upstream commit 4260301135e34180d865426765487113f84e7707. `references/depth/stereo/train.py --help` exits with code 1 at line 11 while importing torchvision.prototype.models.depth.stereo, raising ModuleNotFoundError. A SHA-256 inventory of the complete pinned source tree contains neither a torchvision/prototype directory nor tracked files below it, so execution stops before the model, data, CUDA operators, or gradients are reached. This is an upstream reference/source mismatch and is independent of the Jittor backend. No valid L2/L3 parity, training trajectory, or steady-state timing can therefore be recorded in this round. CREStereo/Sintel data also still require manual provisioning. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On the previous Jittor Ascend runtime, the pinned references/depth/stereo/train.py --help raises ModuleNotFoundError while importing torchvision.prototype.models.depth.stereo. The full upstream source tree at 4260301135e34180d865426765487113f84e7707 lacks torchvision/prototype, so the script stops before loading stereo data. The stereo README at that pin identifies 8b6ba92ce5c48d6db596f6d415a90c128bc5f77b as the last commit with prototype. Its module entry point exports RAFT-Stereo and CREStereo. The model implementations are absent from the pinned source. |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Re-verified on 2027-01-02 on one exclusive zero-contention NVIDIA GeForce RTX 4090 using unpatched merged Jittor/jittor master@e9c108ef8cd256461451d62d361b5b8f4b03cc4d (with core PRs #19598/#19599/#19602/#19608 already merged) against pinned upstream commit 4260301135e34180d865426765487113f84e7707 (strict FP32, TF32 off, backend_fallback=error, 0 fallbacks): unmodified references/video_classification/train.py (r2plus1d_18, 400-class synthetic Kinetics layout, clip-len=8, batch-size=16, 1 train+val epoch + checkpoint save) exited 0 with zero unmerged patches (~121 clips/s steady); video decode and transform matched native torchcodec 0.11.1+cpu bit-for-bit (exact metadata, raw uint8 max_abs=0, FP32 max_abs=0.0, cos=1.0); r2plus1d_18 strict L2/L3 3-step parity (B=4, T=8, 112x112, lr=1e-4) yielded step-0 loss |d|=1.91e-6, logits max_abs=4.38e-6 (cos=1.0), 113 dW min_cos=0.99982, dx cos=0.99988, step-2 logits max_abs=5.36e-2 (tighter than torch.compile control 6.29e-2), eval top5_exact=True; exclusive steady-state speed (B=8, T=8, 112x112, cudnn.deterministic=False on both for fair speed): Jittor train 64.98 ms/step (123.1 clips/s) vs native eager 76.05 ms / compile 74.55 ms (1.170x / 1.147x), eval 18.02 ms (444.0 clips/s) vs eager 24.80 ms / compile 23.26 ms (1.376x / 1.291x). All core blockers are resolved on master with zero unmerged PR dependencies; status remains blocked on the current pin only until compatibility.json advances and full Kinetics provisioning is completed. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The pinned upstream video reference directory lacks utils. After adding the classification reference directory from the same commit to the import path, the previous Jittor run exited with status 1 while reading synthetic Kinetics clips because TorchCodec was missing. Candidate commit f22015a061489625fe551161326456745aac3baa completed the rerun on one Ascend 910B3. The pinned upstream script requires TorchCodec when loading Kinetics, and TorchCodec is absent locally. With PyAV decoding five classes of synthetic clips, a matching five-class head and a single-process reduction helper, R(2+1)D-18 completed one training and validation epoch with backend fallback forbidden and exit code 0. The original TorchCodec and Kinetics workflow remains unverified. |
