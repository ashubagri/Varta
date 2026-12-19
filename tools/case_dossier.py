"""Evidence-gated Markdown dossier rendering for synthetic/private case records.

This module emits a review draft only. It never sends, files, stores or publishes
case records. Callers must keep inputs and rendered output in an approved private
environment; never pass real case records in CI or public issue comments.
"""
from __future__ import annotations

from typing import Any

from case_intelligence import validate_case_record


class DossierValidationError(ValueError):
    """Raised when a case record is not safe to render as a review dossier."""


def render_dossier(record: dict[str, Any]) -> str:
    """Render a minimal evidence-indexed draft after cross-record validation.

    The renderer intentionally omits claimant fields, vault references, addresses,
    folios, certificate/distinctive numbers, signatures, bank data and OCR text.
    It reports unresolved states rather than filling gaps with assumptions.
    """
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
        "# Shareholder recovery dossier — review draft",
        "",
        "> **Private output.** This draft is not legal advice or an external submission. "
        "A human reviewer must inspect the source documents and approve any client-facing representation.",
        "",
        "## Case control",
        f"- Case reference: {record.get('case_ref', 'not supplied')}",
        f"- Case status: {record.get('case_status', 'not supplied')}",
        "- External submission: **not performed**",
        "- Human approval: **required; not granted by generation**",
        "",
        "## Evidence inventory",
        f"- Evidence items: {len(evidence)}",
        f"- Leads: {len(leads)}",
        f"- Holding events: {len(holdings)}",
        f"- Dividend events: {len(dividends)}",
        f"- Registrar objections: {len(objections)}",
        "",
        "| Evidence ID | Verification status |",
        "|---|---|",
    ]
    for item in evidence:
        lines.append(f"| {item.get('evidence_id', 'missing')} | {item.get('verification_status', 'not_checked')} |")

    lines += ["", "## Unidentified or unresolved leads", ""]
    unresolved = [lead for lead in leads if lead.get("issuer_status") != "identified"]
    if unresolved:
        lines += [
            "| Lead ID | Issuer status | Next evidence requirement |",
            "|---|---|---|",
        ]
        for lead in unresolved:
            requirement = lead.get("missing_link") or "Obtain original company-wise filing or another primary issuer identifier."
            lines.append(
                f"| {lead.get('lead_id', 'missing')} | "
                f"{lead.get('issuer_status', 'unverified')} | {requirement} |"
            )
    else:
        lines.append("No unresolved issuer lead is recorded. Verify each identity edge against primary evidence.")

    lines += ["", "## Ownership and corporate actions", ""]
    if not holdings:
        lines.append("No holding events recorded.")
    for event in holdings:
        status = event.get("quantity_status", "not_verified")
        calculated = event.get("calculated_quantity", "not recorded")
        confirmed = event.get("confirmed_allotted_quantity", "not recorded")
        lines.append(
            f"- Event {event.get('event_id', 'unlabelled')}: status **{status}**; "
            f"calculated quantity: {calculated}; independently confirmed allotment: {confirmed}."
        )
        if status == "calculated_only":
            lines.append("  - **Warning:** calculated entitlement is not proof of actual allotment.")

    lines += ["", "## Dividend and IEPF reconciliation", ""]
    if not dividends:
        lines.append("No dividend/IEPF events recorded.")
    for event in dividends:
        lines.append(
            f"- Event {event.get('event_id', 'unlabelled')}: "
            f"status **{event.get('status', 'not_checked')}**; "
            f"filing reference: {event.get('filing_reference', 'not recorded')}."
        )

    lines += ["", "## Registrar objections", ""]
    if not objections:
        lines.append("No objections recorded.")
    for objection in objections:
        lines.append(
            f"- Authority reference {objection.get('authority_ref', 'not recorded')}: "
            f"status **{objection.get('status', 'open')}**; "
            f"next action: {objection.get('next_action', 'not recorded')}."
        )

    lines += [
        "",
        "## Authority routing",
        f"- Authority type: {route.get('authority_type', 'unresolved')}",
        f"- Route status: {route.get('status', 'not_checked')}",
        "- Re-verify current official contact details before any client action.",
        "",
        "## Review and approval",
        "- [ ] Reviewer checked every cited source page/row against the original.",
        "- [ ] Issuer identity and each identity-graph edge supported by primary evidence.",
        "- [ ] Calculated entitlements separated from independently verified allotments.",
        "- [ ] Dividend payment and IEPF transfers supported by direct evidence.",
        "- [ ] Missing evidence and conflicting records retained in the final draft.",
        "- [ ] Privacy reviewer approved the private output destination.",
        "- [ ] Client approved the final representation for the client to send.",
        "",
        "**Generation does not grant approval and cannot trigger external submission.**",
        "",
    ]
    return "\n".join(lines)
