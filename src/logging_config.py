"""One logging setup for the whole project.

Call :func:`setup_logging` once at the start of a script or notebook, then use
``logging.getLogger(__name__)`` in any module. Records carry a UTC timestamp, level, module and
message. Application logs and trading/experiment logs go to separate files under the log folder,
which is ignored by Git.
"""

from __future__ import annotations

import logging
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path

LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
TRADING_LOGGER = "maat.trading"


class UTCFormatter(logging.Formatter):
    """Formatter that always writes timestamps in UTC."""

    converter = time.gmtime

    def formatTime(self, record: logging.LogRecord, datefmt: str | None = None) -> str:  # noqa: N802
        """Format the record time as ISO-like UTC text."""
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", self.converter(record.created))


def _file_handler(path: Path, level: int) -> RotatingFileHandler:
    handler = RotatingFileHandler(path, maxBytes=5_000_000, backupCount=3, encoding="utf-8")
    handler.setLevel(level)
    handler.setFormatter(UTCFormatter(LOG_FORMAT))
    return handler


def setup_logging(
    level: str | int = "INFO",
    log_dir: Path | str = "logs",
    module_levels: dict[str, str | int] | None = None,
) -> None:
    """Configure console and rotating-file logging.

    Calling it again replaces the previous configuration instead of adding handlers twice.

    Args:
        level: Default level for the whole project, for example ``"INFO"``.
        log_dir: Folder for ``app.log`` and ``trading.log``. Created if missing.
        module_levels: Optional per-module levels, for example ``{"src.data": "DEBUG"}``.
    """
    folder = Path(log_dir)
    folder.mkdir(parents=True, exist_ok=True)
    numeric = logging.getLevelName(level.upper()) if isinstance(level, str) else level
    if not isinstance(numeric, int):
        raise ValueError(f"Unknown log level: {level!r}")

    root = logging.getLogger()
    for handler in list(root.handlers):
        root.removeHandler(handler)
        handler.close()
    root.setLevel(numeric)

    console = logging.StreamHandler()
    console.setLevel(numeric)
    console.setFormatter(UTCFormatter(LOG_FORMAT))
    root.addHandler(console)
    root.addHandler(_file_handler(folder / "app.log", numeric))

    trading = logging.getLogger(TRADING_LOGGER)
    for handler in list(trading.handlers):
        trading.removeHandler(handler)
        handler.close()
    trading.addHandler(_file_handler(folder / "trading.log", numeric))
    trading.propagate = False

    for name, module_level in (module_levels or {}).items():
        logging.getLogger(name).setLevel(module_level)
