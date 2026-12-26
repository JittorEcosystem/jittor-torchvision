# Quickstart

If you installed the integration wheel, inspect its declared versions from outside the checkout.

```bash
python -I -c 'import jittor_torchvision as tv; print(tv.compatibility())'
```

1. Install Jittor `2.0.2` (`f0e8625527aa39b62280ba936ada1c791ac2158d`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Follow the [upstream guide](upstream-guide.en.md) to check out
   `4260301135e34180d865426765487113f84e7707` and verify that Python imports
   `torchvision` from that directory.
3. Confirm the integration with `python examples/minimal.py`, then run the official
   examples inside that checkout as their own documentation says (task list and entry
   points on the [support page](support.en.md));
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: Transforms (resize, interpolate) and operators (NMS, roi_align) are the implicit surface everything above depends on.

This checkout has not been validated on a device; commands follow the upstream
documentation.
