"""Tests for centralized configuration, seeding and logging."""

import logging
import random

import pytest

from src.config import (
    CONFIG_NAMES,
    ConfigError,
    load_all,
    load_config,
    save_resolved,
    set_seed,
)
from src.logging_config import TRADING_LOGGER, setup_logging


def test_all_project_configs_load() -> None:
    """Every file in configs/ loads through one function."""
    configs = load_all(environ={})
    assert set(configs) == set(CONFIG_NAMES)
    assert configs["risk"]["max_drawdown"] == 0.05
    assert configs["risk"]["daily_loss_limit"] == 0.01


def test_missing_file(tmp_path) -> None:
    """A missing file gives a clear error."""
    with pytest.raises(ConfigError, match="not found"):
        load_config("nothing", config_dir=tmp_path)


def test_invalid_yaml_and_wrong_shape(tmp_path) -> None:
    """Malformed YAML and non-mapping files are rejected."""
    (tmp_path / "bad.yaml").write_text("a: [unclosed", encoding="utf-8")
    (tmp_path / "list.yaml").write_text("- 1\n- 2\n", encoding="utf-8")
    with pytest.raises(ConfigError, match="not valid YAML"):
        load_config("bad", config_dir=tmp_path)
    with pytest.raises(ConfigError, match="mapping"):
        load_config("list", config_dir=tmp_path)


def test_validation_missing_and_wrong_type(tmp_path) -> None:
    """Required keys are enforced with their types."""
    (tmp_path / "risk.yaml").write_text("max_drawdown: 0.05\n", encoding="utf-8")
    with pytest.raises(ConfigError, match="daily_loss_limit"):
        load_config("risk", config_dir=tmp_path)
    (tmp_path / "risk.yaml").write_text(
        "max_drawdown: high\ndaily_loss_limit: 0.01\n", encoding="utf-8"
    )
    with pytest.raises(ConfigError, match="max_drawdown"):
        load_config("risk", config_dir=tmp_path)


def test_empty_file_is_allowed(tmp_path) -> None:
    """A placeholder file without required keys loads as an empty dictionary."""
    (tmp_path / "ppo.yaml").write_text("", encoding="utf-8")
    assert load_config("ppo", config_dir=tmp_path) == {}


def test_overrides_precedence() -> None:
    """Explicit overrides beat environment variables, which beat the YAML file."""
    env = {"MAAT__BASE__SEED": "7", "MAAT__BASE__LOGGING__LEVEL": "DEBUG"}
    config = load_config("base", environ=env)
    assert config["seed"] == 7
    assert config["logging"]["level"] == "DEBUG"
    config = load_config("base", ["seed=9"], environ=env)
    assert config["seed"] == 9


def test_invalid_override() -> None:
    """An override without '=' is rejected."""
    with pytest.raises(ConfigError, match="Invalid override"):
        load_config("base", ["seed"], environ={})
    with pytest.raises(ConfigError, match="must start with"):
        load_all(["unknown.x=1"], environ={})


def test_save_resolved_roundtrip(tmp_path) -> None:
    """A resolved configuration can be saved and loaded again."""
    config = load_config("risk", ["max_drawdown=0.03"], environ={})
    saved = save_resolved(config, tmp_path / "run" / "risk.yaml")
    assert load_config("risk", config_dir=saved.parent, environ={}) == config


def test_set_seed_reproducible() -> None:
    """The same seed gives the same random numbers."""
    set_seed(42)
    first = random.random()
    set_seed(42)
    assert random.random() == first


def test_logging_shared_format_and_files(tmp_path) -> None:
    """Logs reach the console format and separate application and trading files."""
    setup_logging("INFO", tmp_path)
    logging.getLogger("src.data").info("hello app")
    logging.getLogger(TRADING_LOGGER).info("hello trade")
    for handler in logging.getLogger().handlers + logging.getLogger(TRADING_LOGGER).handlers:
        handler.flush()
    app = (tmp_path / "app.log").read_text(encoding="utf-8")
    trading = (tmp_path / "trading.log").read_text(encoding="utf-8")
    assert "hello app" in app and "hello trade" not in app
    assert "hello trade" in trading
    assert "Z | INFO" in app


def test_logging_rejects_unknown_level(tmp_path) -> None:
    """An unknown level name is an error."""
    with pytest.raises(ValueError, match="Unknown log level"):
        setup_logging("LOUD", tmp_path)
