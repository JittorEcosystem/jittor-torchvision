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
| NVIDIA / CUDA | Verified | official suite references/classification/train.py |

Evidence: `classification:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="depth"></a>

## Depth estimation

Upstream example: [`references/depth`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: references/depth/stereo/train.py builds the model from torchvision.prototype.models.depth.stereo.__dict__[args.model], but torchvision 0.29.2 no longer ships the prototype module (there is no torchvision/prototype in the installed package), so the reference cannot run at this pin; its datasets (CREStereo/Sintel stereo) also need manual provisioning. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="detection"></a>

## Detection

Upstream example: [`references/detection`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite references/detection/train.py |

Evidence: `detection:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="optical-flow"></a>

## Optical flow

Upstream example: [`references/optical_flow`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite references/optical_flow/train.py |

Evidence: `optical-flow:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="segmentation"></a>

## Segmentation

Upstream example: [`references/segmentation`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite references/segmentation/train.py |

Evidence: `segmentation:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="similarity"></a>

## Similarity

Upstream example: [`references/similarity`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Verified | official suite references/similarity/train.py |

Evidence: `similarity:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="video-classification"></a>

## Video classification

Upstream example: [`references/video_classification`](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: references/video_classification/train.py relies on torchvision's video decoding surface (torchvision.io.read_video / VideoReader), but torchvision.io in 0.29.2 no longer exports either (only the image helpers remain), and the Kinetics dataset needs a separate download; the reference cannot run at this pin. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |
