"""Bundle the repository lock when building the wheel."""

from pathlib import Path
from shutil import copyfile

from setuptools import setup
from setuptools.command.build_py import build_py


class BuildPy(build_py):
    def run(self):
        super().run()
        lock = Path(__file__).with_name("compatibility.json")
        copyfile(lock, Path(self.build_lib) / "jittor_torchvision" / lock.name)


setup(cmdclass={"build_py": BuildPy})
