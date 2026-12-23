"""Dependency-free descriptive statistics for homogeneous dividend amount series.

Inputs must represent one currency and one consistently defined measure (for example,
declared amounts OR amounts transferred). This module does not infer ownership,
individual entitlement, payment status, or legal claimability.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation, localcontext, ROUND_HALF_UP
from typing import Iterable


def _amount(value: object) -> Decimal:
    if isinstance(value, bool) or not isinstance(value, (str, int, Decimal)):
        raise TypeError("amounts must be decimal strings, integers or Decimal values")
    try:
        amount = Decimal(value) if isinstance(value, (str, int)) else value
    except (InvalidOperation, ValueError):
        raise ValueError("amount must be a valid decimal number") from None
    if not amount.is_finite():
        raise ValueError("amount must be finite")
    if amount < 0:
        raise ValueError("amount must not be negative")
    return amount


def _plain(value: Decimal) -> str:
    rendered = format(value, "f")
    if "." in rendered:
        rendered = rendered.rstrip("0").rstrip(".")
    return rendered or "0"


def summarise_dividend_amounts(amounts: Iterable[object]) -> dict[str, object]:
    """Summarise one homogeneous, same-currency dividend amount series.

    Mean is rounded to 4 decimal places using ROUND_HALF_UP. Median is exact for
    odd-sized inputs and the arithmetic midpoint for even-sized inputs.
    """
    values = [_amount(value) for value in amounts]
    if not values:
        raise ValueError("at least one dividend amount is required")
    ordered = sorted(values)
    count = len(ordered)
    with localcontext() as context:
        context.prec = 28
        total = sum(ordered, Decimal("0"))
        mean = (total / Decimal(count)).quantize(
            Decimal("0.0001"), rounding=ROUND_HALF_UP
        )
        middle = count // 2
        median = (ordered[middle] if count % 2 else
                  (ordered[middle - 1] + ordered[middle]) / Decimal("2"))
    return {
        "count": count,
        "total": _plain(total),
        "mean": _plain(mean),
        "median": _plain(median),
        "minimum": _plain(ordered[0]),
        "maximum": _plain(ordered[-1]),
        "basis": "descriptive_only_same_currency_same_measure",
        "warning": (
            "Descriptive totals only. Verify issuer, holder, currency, source, "
            "period and whether amounts are declared, unpaid or transferred. "
            "This does not establish individual ownership or entitlement."
        ),
    }
