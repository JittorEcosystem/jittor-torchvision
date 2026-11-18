# Quickstart

1. Install Jittor `2.0.2` (`0a23c2410cf3571e15200466b4caf4019f90d8cf`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Install upstream `torchvision` at `https://github.com/pytorch/vision` @ `4260301135e34180d865426765487113f84e7707`;
3. Keep using the official API; no runtime patch from this repository is involved;
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: Transforms (resize, interpolate) and operators (NMS, roi_align) are the implicit surface everything above depends on.

This checkout has not been validated on a device; commands follow the upstream
documentation.
