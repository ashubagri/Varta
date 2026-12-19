"""Allowlisted, evidence-gated Markdown dossier renderer.

Renders only synthetic-safe identifiers, enumerated statuses and numeric fields.
Never render arbitrary case text, OCR text, names, addresses, folios, vault refs,
source excerpts, objection narratives or missing-link prose. Draft only.
"""
from __future__ import annotations

import re
from typing import Any

from case_intelligence import validate_case_record


class DossierValidationError(ValueError):
    """Raised when the input is not a valid private case record."""


_TOKEN = re.compile(r"^[A-Z0-9][A-Z0-9_.:-]{0,63}$")
_STATUSES = {"verified", "partial", "unverified", "conflicting", "restricted", "not_checked"}
_ISSUER = {"identified", "provisional", "unidentified", "conflicting"}
_QSTATUS = {"verified", "partial", "unresolved", "conflicting", "calculated_only", "not_verified", "issuer_confirmed", "depository_confirmed"}
_AUTHORITY = {"issuer", "rta", "iepfa", "exchange", "depository", "other", "unresolved"}


def _token(value: Any, default: str = "NOT_RECORDED") -> str:
    if isinstance(value, str) and _TOKEN.fullmatch(value):
        return value
    return default


def _enum(value: Any, allowed: set[str], default: str) -> str:
    return value if isinstance(value, str) and value in allowed else default


def _quantity(value: Any) -> str:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return "not recorded"
    if isinstance(value, float) and not value.is_integer():
        return "not recorded"
    return str(int(value))


def render_dossier(record: dict[str, Any]) -> str:
    """Render a review draft while excluding all arbitrary free-text fields."""
    errors = validate_case_record(record)
    if errors:
        raise DossierValidationError("; ".join(errors))

    leads = record.get("leads", [])
    evidence = record.get("evidence", [])
    holdings = record.get("holding_events", [])
    dividends = record.get("dividend_events", [])
    objections = record.get("objections", [])
    route = record.get("authority_route") or {}

    lines = [
        "# Shareholder recovery dossier — review draft", "",
        "> Private review draft only. Generation is not legal advice, approval or external submission.",
        "", "## Case control",
        f"- Case reference: {_token(record.get('case_ref'))}",
        f"- Case status: {_token(record.get('case_status'))}",
        "- External submission: NOT_PERFORMED",
        "- Human approval: REQUIRED",
        "", "## Evidence inventory",
        f"- Evidence items: {len(evidence)}",
        f"- Leads: {len(leads)}",
        f"- Holding events: {len(holdings)}",
        f"- Dividend events: {len(dividends)}",
        f"- Registrar objections: {len(objections)}",
        "", "| Evidence ID | Verification status |", "|---|---|",
    ]
    for item in evidence:
        lines.append(
            f"| {_token(item.get('evidence_id'))} | "
            f"{_enum(item.get('verification_status'), _STATUSES, 'not_checked')} |"
        )

    lines += ["", "## Unidentified or unresolved leads", ""]
    unresolved = [x for x in leads if x.get("issuer_status") != "identified"]
    if unresolved:
        lines += ["| Lead ID | Issuer status | Required next evidence |", "|---|---|---|"]
        for lead in unresolved:
            lines.append(
                f"| {_token(lead.get('lead_id'))} | "
                f"{_enum(lead.get('issuer_status'), _ISSUER, 'unidentified')} | "
                "Original company-wise filing or another primary issuer identifier required. |"
            )
    else:
        lines.append("No unresolved issuer lead is recorded; independently verify each identity edge.")

    lines += ["", "## Ownership and corporate actions", ""]
    if not holdings:
        lines.append("No holding events recorded.")
    for event in holdings:
        status = _enum(event.get("quantity_status"), _QSTATUS, "not_verified")
        lines.append(
            f"- Event {_token(event.get('event_id'))}: status {status}; "
            f"calculated quantity {_quantity(event.get('calculated_quantity'))}; "
            f"independently confirmed allotment {_quantity(event.get('confirmed_allotted_quantity'))}."
        )
        if status == "calculated_only":
            lines.append("  - WARNING: calculated entitlement is not proof of actual allotment.")

    lines += ["", "## Dividend and IEPF reconciliation", ""]
    if not dividends:
        lines.append("No dividend/IEPF events recorded.")
    for event in dividends:
        lines.append(
            f"- Event {_token(event.get('event_id'))}: "
            f"status {_enum(event.get('status'), _STATUSES, 'not_checked')}; "
            f"filing reference {_token(event.get('filing_reference'))}."
        )

    lines += ["", "## Registrar objections", ""]
    if not objections:
        lines.append("No objections recorded.")
    for objection in objections:
        lines.append(
            f"- Reference {_token(objection.get('authority_ref'))}: "
            f"status {_token(objection.get('status'), 'OPEN')}; "
            "next step: obtain and review the registrar's exact written requirement."
        )

    lines += [
        "", "## Authority routing",
        f"- Authority type: {_enum(route.get('authority_type'), _AUTHORITY, 'unresolved')}",
        f"- Route status: {_enum(route.get('status'), _STATUSES, 'not_checked')}",
        "- Re-verify current official contact details before client action.",
        "", "## Review and approval",
        "- [ ] Reviewer checked every cited source page/row against the original.",
        "- [ ] Issuer identity edges supported by primary evidence.",
        "- [ ] Calculated entitlements separated from independently verified allotments.",
        "- [ ] Dividend payment and IEPF transfers supported by direct evidence.",
        "- [ ] Conflicting records and missing evidence retained in private case file.",
        "- [ ] Privacy reviewer approved the private output destination.",
        "- [ ] Client approved any final representation for the client to send.",
        "", "Generation cannot grant approval or trigger external submission.", "",
    ]
    return "\n".join(lines)
