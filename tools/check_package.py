#!/usr/bin/env python3
"""Check a built artifact carries the pinned metadata and nothing else.

Usage: python tools/check_package.py <artifacts-dir>
"""

import pathlib
import sys
import tarfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME = "jittor_torchvision"


def _contents(path):
    if path.suffix == ".whl":
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
            lock = f"{NAME}/compatibility.json"
            return names, archive.read(lock) if names.count(lock) == 1 else None
    with tarfile.open(path) as archive:
        names = archive.getnames()
        lock = path.name.removesuffix(".tar.gz") + "/compatibility.json"
        return names, archive.extractfile(lock).read() if names.count(lock) == 1 else None


def main(argv):
    directory = pathlib.Path(argv[1]) if len(argv) > 1 else ROOT / "dist"
    artifacts = sorted([*directory.glob("*.whl"), *directory.glob("*.tar.gz")])
    if not artifacts:
        print("no artifacts under %s" % directory, file=sys.stderr)
        return 1
    failed = False
    expected = (ROOT / "compatibility.json").read_bytes()
    for artifact in artifacts:
        names, lock = _contents(artifact)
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
