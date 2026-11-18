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
| Ascend | Unverified |

<a id="classification"></a>

## Classification

Upstream example: [`references/classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| NVIDIA / CUDA | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |

<a id="depth"></a>

## Depth estimation

Upstream example: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| NVIDIA / CUDA | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |

<a id="detection"></a>

## Detection

Upstream example: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| NVIDIA / CUDA | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |

<a id="optical-flow"></a>

## Optical flow

Upstream example: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| NVIDIA / CUDA | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |

<a id="segmentation"></a>

## Segmentation

Upstream example: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| NVIDIA / CUDA | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |

<a id="similarity"></a>

## Similarity

Upstream example: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| NVIDIA / CUDA | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| NVIDIA / CUDA | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | torchvision v0.29.2 registers custom ops at import and needs torch._C.DispatchKeySet plus the full dispatcher; torch.ops.load_library now raises ImportError as in #18190, but the import still stops at torch._C.DispatchKeySet |
