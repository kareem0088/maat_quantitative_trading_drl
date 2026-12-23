"""Check that every planned source package exists and can be imported."""

import importlib

import pytest

PACKAGES = [
    "data",
    "data.collectors",
    "volume_profile",
    "features",
    "intelligence",
    "environment",
    "agents",
    "risk",
    "execution",
    "backtesting",
    "evaluation",
    "monitoring",
    "tracking",
    "api",
]


@pytest.mark.parametrize("name", PACKAGES)
def test_package_imports(name: str) -> None:
    """Each planned package is importable from `src`."""
    assert importlib.import_module(f"src.{name}") is not None
