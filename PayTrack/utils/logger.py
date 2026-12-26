"""Centralised logging configuration for PayTrack."""
from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


_LOGGER_NAME = "paytrack"


def setup_logger(
    name: str = _LOGGER_NAME,
    log_level: int = logging.INFO,
    log_file: str | Path | None = None,
) -> logging.Logger:
    """Create/retrieve a rotating file logger without duplicate handlers."""
    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    logger.propagate = False

    if logger.handlers:
        return logger

    if log_file is None:
        project_root = Path(__file__).resolve().parent.parent
        log_dir = project_root / "logs"
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / "paytrack.log"
    else:
        log_file = Path(log_file)
        log_file.parent.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.WARNING)
    logger.addHandler(console_handler)

    return logger


def get_logger(name: str = _LOGGER_NAME) -> logging.Logger:
    """Return the configured application logger."""
    return setup_logger(name=name)


def log_exception(message: str, error: BaseException) -> None:
    """Log an exception with traceback; avoid logging passwords or secrets."""
    logger = get_logger()
    logger.exception("%s: %s", message, error)
