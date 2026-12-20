"""Exact-ratio corporate-action entitlement calculations for VARTA.

Calculations are estimates of scheme/offer entitlements only. They are not
evidence that securities were allotted, credited, dispatched or remain held.
Use only with a separately verified primary corporate-action source.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from fractions import Fraction
from typing import Literal

Rounding = Literal["floor", "half_up", "ceiling"]
SUPPORTED_ACTIONS = {"bonus", "split", "rights", "merger", "demerger"}


@dataclass(frozen=True)
class EntitlementResult:
    action_type: str
    eligible_quantity: int
    ratio_numerator: int
    ratio_denominator: int
    effective_date: str
    rounding: str
    exact_numerator: int
    exact_denominator: int
    whole_share_entitlement: int
    fractional_numerator: int
    fractional_denominator: int
    quantity_status: str
    actual_allotment_confirmed: bool
    evidence_ids: tuple[str, ...]

    def to_dict(self) -> dict:
        result = asdict(self)
        result["evidence_ids"] = list(self.evidence_ids)
        return result


def _round_fraction(value: Fraction, policy: Rounding) -> int:
    if policy == "floor":
        return value.numerator // value.denominator
    if policy == "ceiling":
        return -(-value.numerator // value.denominator)
    if policy == "half_up":
        q, r = divmod(value.numerator, value.denominator)
        return q + (1 if 2 * r >= value.denominator else 0)
    raise ValueError("unsupported rounding policy")


def calculate_entitlement(
    *,
    action_type: str,
    eligible_quantity: int,
    ratio_numerator: int,
    ratio_denominator: int,
    effective_date: str,
    rounding: Rounding = "floor",
    evidence_ids: tuple[str, ...] = (),
) -> EntitlementResult:
    """Calculate a whole-share entitlement without asserting actual allotment.

    Formula: eligible_quantity * ratio_numerator / ratio_denominator.
    Fractions are preserved exactly; no binary floating-point arithmetic.
    """
    if action_type not in SUPPORTED_ACTIONS:
        raise ValueError("unsupported corporate action type")
    if isinstance(eligible_quantity, bool) or eligible_quantity < 0:
        raise ValueError("eligible quantity must be a non-negative integer")
    if not isinstance(eligible_quantity, int):
        raise ValueError("eligible quantity must be an integer")
    if isinstance(ratio_numerator, bool) or not isinstance(ratio_numerator, int) or ratio_numerator < 0:
        raise ValueError("ratio numerator must be a non-negative integer")
    if isinstance(ratio_denominator, bool) or not isinstance(ratio_denominator, int) or ratio_denominator <= 0:
        raise ValueError("ratio denominator must be a positive integer")
    if not effective_date or len(effective_date) != 10:
        raise ValueError("effective date must be YYYY-MM-DD")
    from datetime import date
    try:
        parsed = date.fromisoformat(effective_date)
    except ValueError as exc:
        raise ValueError("effective date must be a valid YYYY-MM-DD date") from exc
    if parsed.isoformat() != effective_date:
        raise ValueError("effective date must be canonical YYYY-MM-DD")
    if rounding not in {"floor", "half_up", "ceiling"}:
        raise ValueError("unsupported rounding policy")
    if not evidence_ids or any(not isinstance(x, str) or not x.strip() for x in evidence_ids):
        raise ValueError("at least one primary evidence reference is required")
    exact = Fraction(eligible_quantity * ratio_numerator, ratio_denominator)
    whole = _round_fraction(exact, rounding)
    fractional = exact - whole
    return EntitlementResult(
        action_type=action_type,
        eligible_quantity=eligible_quantity,
        ratio_numerator=ratio_numerator,
        ratio_denominator=ratio_denominator,
        effective_date=effective_date,
        rounding=rounding,
        exact_numerator=exact.numerator,
        exact_denominator=exact.denominator,
        whole_share_entitlement=whole,
        fractional_numerator=fractional.numerator,
        fractional_denominator=fractional.denominator,
        quantity_status="calculated_only",
        actual_allotment_confirmed=False,
        evidence_ids=tuple(evidence_ids),
    )
