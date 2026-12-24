"""Explicit, clock-injected freshness checks for source manifests."""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any


def _aware_datetime(value: str, field: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be an ISO-8601 datetime")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise ValueError(f"{field} must be an ISO-8601 datetime") from None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field} must include an explicit timezone")
    return parsed


def evaluate_source_freshness(
    retrieved_at: str,
    as_of: str,
    max_age_days: int,
) -> dict[str, Any]:
    """Return fresh/stale/future status; caller supplies the reference clock."""
    if isinstance(max_age_days, bool) or not isinstance(max_age_days, int) or max_age_days <= 0:
        raise ValueError("max_age_days must be a positive integer")
    retrieved = _aware_datetime(retrieved_at, "retrieved_at")
    reference = _aware_datetime(as_of, "as_of")
    age = reference - retrieved
    age_seconds = int(age.total_seconds())
    if age.total_seconds() < 0:
        return {
            "status": "future_timestamp",
            "age_seconds": age_seconds,
            "max_age_days": max_age_days,
            "warning": "Future-dated retrieval metadata requires source review.",
        }
    status = "fresh" if age <= timedelta(days=max_age_days) else "stale"
    return {
        "status": status,
        "age_seconds": age_seconds,
        "max_age_days": max_age_days,
        "warning": "Freshness is a time check only; it does not verify source authority or content accuracy.",
    }
