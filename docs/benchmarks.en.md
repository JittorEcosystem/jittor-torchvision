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
|---|---|---|---|---|
| pending | pending | — | — | — |

The workloads are the official upstream examples in `support/tasks.json`, run inside an
upstream checkout as their own documentation says (links on the
[support page](support.en.md)). The caller fixes the upstream version, device, dtype,
seed and workload sizes on both sides; only back-to-back pairs in the same window are
comparable (machine load swings). Cold start (first compilation) is excluded from steady
state.
