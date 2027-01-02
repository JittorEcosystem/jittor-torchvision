# Benchmarks

[Chinese](benchmarks.md) · [English](benchmarks.en.md)

This checkout has **no device measurement yet**; the table below only fixes the
convention and is filled in after the first real run.

Before timing, [verify the import path](upstream-guide.en.md) in the Jittor environment
and independently confirm the source revision in the native environment.
Use the same upstream version and commit, input, dtype and seed. Report the steady-state
median after warmup. Measure the native reference in an independent environment with
the same configuration. Record the tested Jittor commit, chip model and device count.
Run both sides on the same physical devices. For task acceptance, set `device_count`
to the number of devices used.
The [suite runner](testing.en.md) records a single pytest run in JSON and JUnit XML.
When citing Jittor suite results, confirm that `backend` is `jittor` and include
the suite name and selected test paths from the JSON.
For MaxViT smoke, match the reported CPU or GPU model to the device used for the run.
Check that `nodes` is a nonempty list of test IDs, each a nonblank string.
Record suite results separately. Check the device, upstream example path and
`upstream_commit` on both sides before citing [task evidence](testing.en.md#task-pass-evidence).
For official test runs, also verify that `backend` is `jittor`, pytest exited with code 0 and applicable
tests had no failures, errors or skips.
Confirm that the cited `run_id` appears in exactly one of `official_runs` and `example_runs`.
Verify framework sources again in the benchmark processes. Measure latency and throughput
separately on the current pin. The Jittor side must run without fallback and with
outputs on the claimed device.

| Task | Workload | Jittor median | Native median | Ratio |
| MaxViT window | 1×3×224×224 FP32 partition/reconstruct | 34.69 µs CUDA / 299.83 µs CPU | 56.74 µs CUDA / 245.13 µs CPU | 0.611× CUDA / 1.223× CPU |
| MaxViT grid | 1×3×224×224 FP32 partition/swap/reconstruct | 53.31 µs CUDA / 297.71 µs CPU | 65.83 µs CUDA / 161.22 µs CPU | 0.810× CUDA / 1.847× CPU |
| MaxViT SGD step | four FP32 forward/backward updates | 391.08 µs CUDA / 787.82 µs CPU | 388.21 µs CUDA / 679.66 µs CPU | 1.007× CUDA / 1.159× CPU |

The workloads are the official upstream examples in `support/tasks.json`, run inside an
upstream checkout as their own documentation says (links on the
[support page](support.en.md)). The caller fixes the upstream version, device, dtype,
seed and workload sizes on both sides; only back-to-back pairs in the same window are
comparable (machine load swings). Cold start (first compilation) is excluded from steady
state.


Measured on Jittor/jittor `891c51320fe960ab6b63730878b4bcf42f0e8e3c` and native PyTorch 2.11.0+cu128 on one RTX 4090 and AMD EPYC 7543 allocation. FP32, TF32 disabled, strict kernel math, zero Jittor fallback. All 38 fixture, forward, loss, gradient and updated-weight arrays were byte-identical. Cold first-call times were excluded from steady medians.
