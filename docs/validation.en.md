# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Verified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Unverified |

<a id="classification"></a>

## Classification

Upstream example: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: under the shim, import torchvision calls torch.ops.load_library for _C_stable from torchvision/extension.py and the current pin raises TypeError: '_OpNamespace' object is not callable; jittor-compat substitutes its own torchvision subset, which lacks the datasets and compiled ops the reference scripts use. Proposed fix: Jittor/jittor#18190. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="depth"></a>

## Depth estimation

Upstream example: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: under the shim, import torchvision calls torch.ops.load_library for _C_stable from torchvision/extension.py and the current pin raises TypeError: '_OpNamespace' object is not callable; jittor-compat substitutes its own torchvision subset, which lacks the datasets and compiled ops the reference scripts use. Proposed fix: Jittor/jittor#18190. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="detection"></a>

## Detection

Upstream example: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: under the shim, import torchvision calls torch.ops.load_library for _C_stable from torchvision/extension.py and the current pin raises TypeError: '_OpNamespace' object is not callable; jittor-compat substitutes its own torchvision subset, which lacks the datasets and compiled ops the reference scripts use. Proposed fix: Jittor/jittor#18190. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="optical-flow"></a>

## Optical flow

Upstream example: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: under the shim, import torchvision calls torch.ops.load_library for _C_stable from torchvision/extension.py and the current pin raises TypeError: '_OpNamespace' object is not callable; jittor-compat substitutes its own torchvision subset, which lacks the datasets and compiled ops the reference scripts use. Proposed fix: Jittor/jittor#18190. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="segmentation"></a>

## Segmentation

Upstream example: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: under the shim, import torchvision calls torch.ops.load_library for _C_stable from torchvision/extension.py and the current pin raises TypeError: '_OpNamespace' object is not callable; jittor-compat substitutes its own torchvision subset, which lacks the datasets and compiled ops the reference scripts use. Proposed fix: Jittor/jittor#18190. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="similarity"></a>

## Similarity

Upstream example: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: under the shim, import torchvision calls torch.ops.load_library for _C_stable from torchvision/extension.py and the current pin raises TypeError: '_OpNamespace' object is not callable; jittor-compat substitutes its own torchvision subset, which lacks the datasets and compiled ops the reference scripts use. Proposed fix: Jittor/jittor#18190. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: under the shim, import torchvision calls torch.ops.load_library for _C_stable from torchvision/extension.py and the current pin raises TypeError: '_OpNamespace' object is not callable; jittor-compat substitutes its own torchvision subset, which lacks the datasets and compiled ops the reference scripts use. Proposed fix: Jittor/jittor#18190. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |
