# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Unit tests first, then the common core tasks. A state is the declared support boundary; it becomes verified only after a real run bound to the current pin.

| Task | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Unit tests](testing.md) | Verified | Unverified | Unverified | Unverified |
| [Classification training and inference](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification) | Unverified | Unverified | Not applicable | Unverified |
| [Detection training and inference](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection) | Unverified | Unverified | Not applicable | Unverified |
| [Segmentation training and inference](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation) | Unverified | Unverified | Not applicable | Unverified |
