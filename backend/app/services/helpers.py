import json
from typing import Any

import pandas as pd


def safe_str(value: Any) -> str:
    if pd.isna(value):
        return ""
    return str(value).strip()


def clean_text(value: str, max_chars: int | None = None) -> str:
    # Normalize to valid UTF-8 text to avoid vector DB insertion issues.
    text = (value or "").encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")
    if max_chars is not None:
        return text[:max_chars]
    return text


def safe_float(value: Any) -> float | None:
    if pd.isna(value):
        return None
    try:
        text = str(value).replace(",", "").strip()
        if not text:
            return None
        return float(text)
    except (ValueError, TypeError):
        return None


def safe_int(value: Any) -> int | None:
    number = safe_float(value)
    if number is None:
        return None
    return int(number)


def safe_bool(value: Any) -> bool | None:
    if pd.isna(value):
        return None
    text = str(value).strip().lower()
    if text in {"true", "yes", "y", "1", "available", "in stock"}:
        return True
    if text in {"false", "no", "n", "0", "not available", "out of stock"}:
        return False
    return None


def compact_text(*parts: str) -> str:
    return " | ".join([part for part in parts if part and part.strip()])


def safe_json_loads(text: str) -> dict[str, Any]:
    try:
        loaded = json.loads(text)
        if isinstance(loaded, dict):
            return loaded
    except json.JSONDecodeError:
        pass
    return {}


def normalize_url(value: Any) -> str | None:
    text = safe_str(value)
    if not text:
        return None
    # Dataset URLs are often wrapped in quotes.
    if len(text) >= 2 and text[0] == '"' and text[-1] == '"':
        text = text[1:-1].strip()
    if text.startswith("http://") or text.startswith("https://"):
        return text
    return None


def extract_first_url_from_json_list(value: Any) -> str | None:
    text = safe_str(value)
    if not text:
        return None
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        return normalize_url(text)
    if isinstance(parsed, list) and parsed:
        return normalize_url(parsed[0])
    return None
