#!/usr/bin/env python3
"""Check a built artifact carries the pinned metadata and nothing else.

Usage: python tools/check_package.py <artifacts-dir>
"""

from collections import Counter
from email import message_from_bytes
import json
import pathlib
import sys
import tarfile
import zipfile

from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME = "jittor_torchvision"


def _contents(path):
    if path.suffix == ".whl":
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
            lock = f"{NAME}/compatibility.json"
            metadata = [n for n in names if n.endswith(".dist-info/METADATA") and n.count("/") == 1]
            return (
                names,
                archive.read(lock) if names.count(lock) == 1 else None,
                archive.read(metadata[0]) if len(metadata) == 1 else b"",
            )
    with tarfile.open(path) as archive:
        names = archive.getnames()
        root = path.name.removesuffix(".tar.gz")
        lock = f"{root}/compatibility.json"
        metadata = f"{root}/PKG-INFO"
        return (
            names,
            archive.extractfile(lock).read() if names.count(lock) == 1 else None,
            archive.extractfile(metadata).read() if names.count(metadata) == 1 else b"",
        )


def _framework_requirements(metadata):
    fields = message_from_bytes(metadata).get_all("Requires-Dist", [])
    return [
        req for req in map(Requirement, fields)
        if canonicalize_name(req.name) in ("jittor", "jittor-compat")
    ]


def main(argv):
    directory = pathlib.Path(argv[1]) if len(argv) > 1 else ROOT / "dist"
    artifacts = sorted([*directory.glob("*.whl"), *directory.glob("*.tar.gz")])
    if not artifacts:
        print("no artifacts under %s" % directory, file=sys.stderr)
        return 1
    failed = False
    expected = (ROOT / "compatibility.json").read_bytes()
    source = json.loads(expected)["framework_source"]
    repository = source["repository"].removeprefix("https://github.com/").rstrip("/")
    url = f"https://codeload.github.com/{repository}/tar.gz/{source['commit']}"
    pins = [Requirement(f"jittor @ {url}"), Requirement(f"jittor-compat @ {url}#subdirectory=compat")]
    for artifact in artifacts:
        names, lock, metadata = _contents(artifact)
        requirements = _framework_requirements(metadata)
        if Counter(requirements) != Counter(pins):
            print(f"{artifact.name}: expected framework requirements {pins}, found {requirements}",
                  file=sys.stderr)
            failed = True
        if lock != expected:
            print(f"{artifact.name}: expected one byte-identical compatibility.json", file=sys.stderr)
            failed = True
        package = [name for name in names if NAME in name and name.endswith(".py")]
        if not package:
            print("%s: no %s modules" % (artifact.name, NAME), file=sys.stderr)
            failed = True
        data = [name for name in names if "/tests/" in name or name.startswith("tests/")]
        if data:
            print("%s: ships test files (%s)" % (artifact.name, data[0]), file=sys.stderr)
            failed = True
        print("%s: %d files, %d in the package" % (artifact.name, len(names), len(package)))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
