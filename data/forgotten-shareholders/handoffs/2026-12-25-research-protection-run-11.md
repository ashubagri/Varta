# VARTA Research Protection — Run 11 handoff

**Date:** 25 December 2026
**Repository:** `ashubagri/Varta`
**Protection branch:** `research-protection-controlled-individual-2026-12-25`
**Main baseline:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`
**PR:** #158 — open, draft, unmerged.

## Work completed
- Inspected all five files in `data/forgotten-shareholders/case-intelligence/`: README, JSON case schema, blank dossier template, synthetic evidence-ledger CSV and private-document security architecture.
- Updated the two matching rows in `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`; inventory remains 60 rows.
- Appended Run 11 findings and boundaries to `docs/RESEARCH-EXPOSURE-AUDIT.md`.

## Findings
- Public/private boundary is explicitly specified: public repo may hold schemas, generic workflows, public issuer evidence and synthetic tests; it must not hold populated client records or investor-wise IEPF schedules.
- No secure private case-management service is implemented. Live upload/intake must remain disabled. Do not send real documents to public OCR or analytics.
- The case schema is only a data contract. The dossier template is blank. The evidence-ledger CSV contains one synthetic example row only. The security architecture is a release specification, not evidence that controls are deployed.
- No real claimant record or credential observed in the five files. This is not repository-wide or Git-history clearance.

## Safety and scope
- No main edit, merge, deployment, data migration, deletion, history rewrite, live intake or vendor selection.
- No actual security gateway deployed. Do not claim protection against screenshots/manual copying.

## Next actions
1. Continue review of remaining rows in the 60-row inventory; record exact content, provenance/licensing, consumers and scan scope.
2. Map every public browser fetch and workflow dependency before proposing any data separation.
3. Conduct full repository and Git-history S1/C1 scan with safe handling of any findings; never reproduce secret values in public notes.
4. Build synthetic-only selective-response and anti-enumeration tests without choosing a vendor.
5. Re-run exact-head CI and verify PR #158 state before reporting.
6. Keep PR #158 draft and main unchanged pending independent privacy/security/accessibility and Indian legal review.
