"""Checks that the Python environment defined in pyproject.toml is usable."""

import importlib
import sys

import pytest

CORE_LIBRARIES = [
    "numpy",
    "polars",
    "pandas",
    "pyarrow",
    "scipy",
    "statsmodels",
    "filterpy",
    "torch",
    "gymnasium",
    "stable_baselines3",
    "sb3_contrib",
    "mlflow",
    "yaml",
]


def test_supported_python_version():
    assert (3, 11) <= sys.version_info[:2] < (3, 14)


@pytest.mark.parametrize("module_name", CORE_LIBRARIES)
def test_core_library_imports(module_name):
    importlib.import_module(module_name)


def test_project_package_is_discoverable():
    import src

    assert src.__version__ == "0.1.0"
