"""Input validation helpers for PayTrack.

Each validator returns (is_valid, message). These functions do not display
Streamlit messages and can therefore be reused by forms, tests and services.
"""
from __future__ import annotations

import math
import re
from datetime import date
from typing import Any


USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{3,30}$")


def validate_username(username: str) -> tuple[bool, str]:
    value = str(username or "").strip()
    if not value:
        return False, "Username is required."
    if not USERNAME_PATTERN.fullmatch(value):
        return False, "Use 3-30 characters: letters, numbers, dot, underscore or hyphen."
    return True, "Username is valid."


def validate_password(password: str) -> tuple[bool, str]:
    value = str(password or "")
    if len(value) < 8:
        return False, "Password must contain at least 8 characters."
    if not re.search(r"[A-Za-z]", value):
        return False, "Password must contain at least one letter."
    if not re.search(r"\d", value):
        return False, "Password must contain at least one number."
    return True, "Password is valid."


def validate_password_confirmation(password: str, confirmation: str) -> tuple[bool, str]:
    if not password:
        return False, "Password is required."
    if password != confirmation:
        return False, "Passwords do not match."
    return True, "Passwords match."


def validate_amount(amount: Any) -> tuple[bool, str]:
    try:
        value = float(amount)
    except (TypeError, ValueError):
        return False, "Enter a valid transaction amount."
    if not math.isfinite(value):
        return False, "Amount must be a finite number."
    if value <= 0:
        return False, "Amount must be greater than zero."
    if value > 100_000_000:
        return False, "Amount is above the permitted limit."
    return True, "Amount is valid."


def validate_category(category: str) -> tuple[bool, str]:
    value = str(category or "").strip()
    if not value:
        return False, "Select a transaction category."
    if len(value) > 50:
        return False, "Category must be 50 characters or fewer."
    return True, "Category is valid."


def validate_payment_mode(payment_mode: str) -> tuple[bool, str]:
    value = str(payment_mode or "").strip()
    if not value:
        return False, "Select a payment mode."
    if len(value) > 40:
        return False, "Payment mode must be 40 characters or fewer."
    return True, "Payment mode is valid."


def validate_transaction(transaction: dict[str, Any]) -> tuple[bool, str]:
    """Validate the common fields used by PayTrack transaction forms."""
    checks = (
        validate_amount(transaction.get("amount")),
        validate_category(transaction.get("category")),
        validate_payment_mode(transaction.get("payment_mode")),
    )
    for is_valid, message in checks:
        if not is_valid:
            return False, message

    transaction_date = transaction.get("date")
    if transaction_date in (None, ""):
        return False, "Transaction date is required."
    if isinstance(transaction_date, date):
        parsed_date = transaction_date
    else:
        try:
            parsed_date = date.fromisoformat(str(transaction_date)[:10])
        except ValueError:
            return False, "Enter a valid transaction date."

    if parsed_date > date.today():
        return False, "Transaction date cannot be in the future."

    return True, "Transaction details are valid."
