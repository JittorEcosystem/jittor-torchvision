# Quickstart

1. Install Jittor `2.0.2` (`8fc18f076ab0066c0e9bf980a43b5c397eb1d413`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Check out upstream `https://github.com/pytorch/vision` at the pinned commit `4260301135e34180d865426765487113f84e7707`;
3. Confirm the integration with `python examples/minimal.py`, then run the official
   examples inside that checkout as their own documentation says (task list and entry
   points on the [support page](support.en.md));
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: Transforms (resize, interpolate) and operators (NMS, roi_align) are the implicit surface everything above depends on.

This checkout has not been validated on a device; commands follow the upstream
documentation.
