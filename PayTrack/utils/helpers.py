"""Reusable helper functions for the PayTrack application.

This module uses only Python's standard library. Keep UI-specific code in
Streamlit pages and database-specific code in the database package.
"""
from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path
from typing import Any


def get_project_root() -> Path:
    """Return the PayTrack project root (the parent of the utils folder)."""
    return Path(__file__).resolve().parent.parent


def ensure_directory(path: str | Path) -> Path:
    """Create a directory if it does not already exist and return its path."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def format_currency(value: Any, currency_symbol: str = "₹", decimals: int = 2) -> str:
    """Format a numeric value as Indian Rupees by default."""
    try:
        amount = float(value)
    except (TypeError, ValueError):
        amount = 0.0
    return f"{currency_symbol}{amount:,.{decimals}f}"


def safe_float(value: Any, default: float = 0.0) -> float:
    """Convert a value to float without raising conversion errors."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def format_date(value: date | datetime | str, output_format: str = "%d-%m-%Y") -> str:
    """Format date/datetime/string values consistently."""
    if isinstance(value, datetime):
        parsed = value
    elif isinstance(value, date):
        parsed = datetime.combine(value, datetime.min.time())
    else:
        text = str(value).strip()
        parsed = None
        for pattern in ("%Y-%m-%d", "%d-%m-%Y", "%Y/%m/%d", "%d/%m/%Y"):
            try:
                parsed = datetime.strptime(text, pattern)
                break
            except ValueError:
                continue
        if parsed is None:
            return text
    return parsed.strftime(output_format)


def load_json(file_path: str | Path, default: Any = None) -> Any:
    """Load JSON safely; return default if the file is missing or invalid."""
    path = Path(file_path)
    if not path.exists():
        return default
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return default


def save_json(file_path: str | Path, data: Any) -> None:
    """Save JSON data, creating its parent directory when needed."""
    path = Path(file_path)
    ensure_directory(path.parent)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False, default=str)


def month_label(value: date | datetime | str) -> str:
    """Return a readable month label such as 'Dec 2026'."""
    if isinstance(value, str):
        parsed = datetime.fromisoformat(value[:10])
    elif isinstance(value, datetime):
        parsed = value
    else:
        parsed = datetime.combine(value, datetime.min.time())
    return parsed.strftime("%b %Y")
