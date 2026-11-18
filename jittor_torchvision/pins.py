"""What this integration is pinned against."""

import json
import pathlib

PACKAGE = "jittor-torchvision"
MODULE = "jittor_torchvision"
VERSION = "2.0.0.dev1"

FRAMEWORK_REPOSITORY = "https://github.com/Jittor/jittor"
FRAMEWORK_COMMIT = "0a23c2410cf3571e15200466b4caf4019f90d8cf"
FRAMEWORK_VERSION = "2.0.2"
REQUIRED_FRAMEWORK_CAPABILITY = "backend_compute_stream_acquire"

UPSTREAM_PACKAGE = "torchvision"
UPSTREAM_REPOSITORY = "https://github.com/pytorch/vision"
UPSTREAM_VERSION = "v0.29.2"
UPSTREAM_COMMIT = "4260301135e34180d865426765487113f84e7707"


def compatibility():
    path = pathlib.Path(__file__).resolve().parents[1] / "compatibility.json"
    return json.loads(path.read_text(encoding="utf-8"))


def describe_versions():
    return {
        "framework": FRAMEWORK_VERSION,
        "framework_commit": FRAMEWORK_COMMIT,
        "upstream": UPSTREAM_VERSION,
        "upstream_commit": UPSTREAM_COMMIT,
    }
