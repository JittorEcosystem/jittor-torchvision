# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Upstream unit tests come first, followed by official tasks. Tasks with a passing record appear first, followed by partially verified tasks. Task names link to examples at the pinned upstream commit. Device statuses link to validation details. New task records must give the number of devices used. The suite runner verifies Jittor and compat sources before collection and reads nodes only from the JUnit report produced by that pytest run. Current suite records require `jittor` as the `backend`. Suite names and test paths must match `support/upstream-suites.json`.

This integration pins [torchvision v0.29.2](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707) and [Jittor 2.0.2](https://github.com/uyzhang/jittor/tree/f0e8625527aa39b62280ba936ada1c791ac2158d).

[Validation](validation.en.md) · [Acceptance and reproduction](testing.en.md)

| Item | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Upstream unit tests](testing.en.md) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Passed](validation.en.md#unit-tests) · Jittor `f0e8625527aa`<br>Selected test nodes (2) |
| [Classification](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/classification) | [Unverified](validation.en.md#classification) | [Passed (historical)](validation.en.md#classification)<br>Selected test run | [Not applicable](validation.en.md#classification) | [Passed](validation.en.md#classification)<br>Official example run |
| [Detection](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/detection) | [Unverified](validation.en.md#detection) | [Passed (historical)](validation.en.md#detection)<br>Selected test run | [Not applicable](validation.en.md#detection) | [Blocked](validation.en.md#detection) |
| [Optical flow](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/optical_flow) | [Unverified](validation.en.md#optical-flow) | [Passed (historical)](validation.en.md#optical-flow)<br>Selected test run | [Not applicable](validation.en.md#optical-flow) | [Blocked](validation.en.md#optical-flow) |
| [Segmentation](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/segmentation) | [Unverified](validation.en.md#segmentation) | [Passed (historical)](validation.en.md#segmentation)<br>Selected test run | [Not applicable](validation.en.md#segmentation) | [Blocked](validation.en.md#segmentation) |
| [Similarity](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/similarity) | [Unverified](validation.en.md#similarity) | [Passed (historical)](validation.en.md#similarity)<br>Selected test run | [Not applicable](validation.en.md#similarity) | [Blocked](validation.en.md#similarity) |
| [Depth estimation](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/depth) | [Unverified](validation.en.md#depth) | [Blocked](validation.en.md#depth) | [Not applicable](validation.en.md#depth) | [Blocked](validation.en.md#depth) |
| [Video classification](https://github.com/pytorch/vision/tree/4260301135e34180d865426765487113f84e7707/references/video_classification) | [Unverified](validation.en.md#video-classification) | [Blocked](validation.en.md#video-classification) | [Not applicable](validation.en.md#video-classification) | [Blocked](validation.en.md#video-classification) |

Passed applies to the recorded scope. Historical passes preserve earlier results and do not establish support for the current Jittor commit. Partially verified indicates incomplete coverage or an unsuccessful suite run. Suite records require a nonempty list of test IDs in `nodes`, each a nonblank string. A suite passes when pytest runs at least one applicable test, exits with code 0 and reports no failures, errors or skips among applicable tests. The same conditions apply to official tests cited for current and historical task passes. Blocked means validation could not finish under the current conditions. Unverified means no validation conclusion is recorded. Not applicable means the item is outside the validation scope for that device.
