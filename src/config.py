"""Centralized configuration loading.

Every YAML file in ``configs/`` is loaded through :func:`load_config`. Values can be overridden
from environment variables and from command-line style arguments, and the resolved configuration
of a run can be saved next to its results. :func:`set_seed` seeds every random generator from the
configuration so experiments are reproducible.

Override precedence, lowest to highest: YAML file, environment variables, explicit overrides.

Environment variables use the form ``MAAT__<SECTION>__<KEY>=<value>``, for example
``MAAT__BASE__LOGGING__LEVEL=DEBUG`` overrides ``logging.level`` in ``configs/base.yaml``.
Explicit overrides use dotted keys: ``["logging.level=DEBUG", "seed=7"]``.
Values are parsed as YAML, so ``0.05`` is a number and ``true`` is a boolean.
Secrets belong in the environment or a git-ignored ``.env`` file, never in YAML.
"""

from __future__ import annotations

import copy
import os
import random
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

import yaml

CONFIG_DIR = Path(__file__).resolve().parent.parent / "configs"
ENV_PREFIX = "MAAT__"

CONFIG_NAMES = (
    "base",
    "data",
    "volume_profile",
    "kalman",
    "features",
    "environment",
    "ppo",
    "risk",
    "evaluation",
)

# Keys that must exist, with their expected types. Files without an entry may be empty for now.
REQUIRED: dict[str, dict[str, type | tuple[type, ...]]] = {
    "base": {"seed": int, "logging": dict},
    "risk": {"max_drawdown": (int, float), "daily_loss_limit": (int, float)},
}


class ConfigError(ValueError):
    """Raised when a configuration file or override is missing, malformed or invalid."""


def _parse_value(text: str) -> Any:
    try:
        return yaml.safe_load(text)
    except yaml.YAMLError:
        return text


def _set_path(data: dict[str, Any], keys: list[str], value: Any) -> None:
    node = data
    for key in keys[:-1]:
        child = node.get(key)
        if not isinstance(child, dict):
            child = {}
            node[key] = child
        node = child
    node[keys[-1]] = value


def _env_overrides(name: str, environ: Mapping[str, str]) -> list[tuple[list[str], Any]]:
    prefix = f"{ENV_PREFIX}{name.upper()}__"
    found = []
    for var, raw in environ.items():
        if var.startswith(prefix):
            keys = [part.lower() for part in var[len(prefix) :].split("__") if part]
            if keys:
                found.append((keys, _parse_value(raw)))
    return found


def _cli_overrides(overrides: Iterable[str]) -> list[tuple[list[str], Any]]:
    found = []
    for item in overrides:
        key, sep, raw = item.partition("=")
        if not sep or not key.strip():
            raise ConfigError(f"Invalid override '{item}'. Use the form key.subkey=value.")
        found.append((key.strip().split("."), _parse_value(raw)))
    return found


def validate(name: str, config: Mapping[str, Any]) -> None:
    """Check that the required keys of a configuration exist and have the right type.

    Args:
        name: Configuration name, for example ``"risk"``.
        config: The loaded configuration.

    Raises:
        ConfigError: If a required key is missing or has the wrong type.
    """
    for key, expected in REQUIRED.get(name, {}).items():
        if key not in config:
            raise ConfigError(f"Config '{name}': missing required key '{key}'.")
        value = config[key]
        if isinstance(value, bool) or not isinstance(value, expected):
            raise ConfigError(
                f"Config '{name}': key '{key}' has type {type(value).__name__}, "
                f"expected {expected}."
            )


def load_config(
    name: str,
    overrides: Iterable[str] = (),
    config_dir: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Load one configuration file, apply overrides and validate it.

    Args:
        name: File name without extension, for example ``"risk"`` for ``configs/risk.yaml``.
        overrides: Dotted ``key=value`` strings that take precedence over everything else.
        config_dir: Folder holding the YAML files. Defaults to the project ``configs/``.
        environ: Environment to read overrides from. Defaults to ``os.environ``.

    Returns:
        The resolved configuration. An empty file gives an empty dictionary.

    Raises:
        ConfigError: If the file is missing or malformed, an override is invalid, or validation
            fails.
    """
    folder = Path(config_dir) if config_dir else CONFIG_DIR
    path = folder / f"{name}.yaml"
    if not path.is_file():
        raise ConfigError(f"Config file not found: {path}")
    try:
        loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        raise ConfigError(f"Config file {path} is not valid YAML: {error}") from error
    if loaded is None:
        loaded = {}
    if not isinstance(loaded, dict):
        raise ConfigError(f"Config file {path} must contain a mapping at the top level.")

    config = copy.deepcopy(loaded)
    env = os.environ if environ is None else environ
    for keys, value in _env_overrides(name, env) + _cli_overrides(overrides):
        _set_path(config, keys, value)
    validate(name, config)
    return config


def load_all(
    overrides: Iterable[str] = (),
    config_dir: Path | str | None = None,
    environ: Mapping[str, str] | None = None,
) -> dict[str, dict[str, Any]]:
    """Load every project configuration file.

    Args:
        overrides: Dotted ``name.key=value`` strings, for example ``"base.seed=7"``.
        config_dir: Folder holding the YAML files. Defaults to the project ``configs/``.
        environ: Environment to read overrides from. Defaults to ``os.environ``.

    Returns:
        A dictionary mapping each configuration name to its resolved content.

    Raises:
        ConfigError: If any file fails to load or an override names an unknown file.
    """
    per_file: dict[str, list[str]] = {name: [] for name in CONFIG_NAMES}
    for item in overrides:
        name, sep, rest = item.partition(".")
        if not sep or name not in per_file:
            raise ConfigError(
                f"Override '{item}' must start with one of: {', '.join(CONFIG_NAMES)}."
            )
        per_file[name].append(rest)
    return {
        name: load_config(name, per_file[name], config_dir=config_dir, environ=environ)
        for name in CONFIG_NAMES
    }


def save_resolved(config: Mapping[str, Any], path: Path | str) -> Path:
    """Write a resolved configuration to disk so it can be stored with experiment results.

    Args:
        config: The resolved configuration, one file or the result of :func:`load_all`.
        path: Destination YAML file. Parent folders are created.

    Returns:
        The path that was written.
    """
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(yaml.safe_dump(dict(config), sort_keys=True), encoding="utf-8")
    return target


def set_seed(seed: int) -> int:
    """Seed Python, NumPy and PyTorch (if installed) random generators.

    Args:
        seed: The seed value, normally ``base.seed`` from the configuration.

    Returns:
        The seed that was applied.
    """
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    try:
        import numpy as np

        np.random.seed(seed)  # noqa: NPY002
    except ImportError:  # pragma: no cover
        pass
    try:
        import torch

        torch.manual_seed(seed)
    except ImportError:  # pragma: no cover
        pass
    return seed
