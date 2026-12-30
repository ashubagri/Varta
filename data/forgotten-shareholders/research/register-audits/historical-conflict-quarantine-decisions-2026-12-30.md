# Historical issuer/security conflict quarantine decisions — 30 December 2026

**Repository:** `ashubagri/Varta`  
**Scope:** 11 unresolved conflict items in the Individual Wealth Finder acceptance ledger.  
**Disposition:** One separate ID-integrity conflict (CON-12) is corrected; these 11 items are quarantined, not resolved.

## Quarantine rule

A quarantined item remains visible as a research lead but is excluded from canonical issuer/security joins. Until the specified primary evidence is obtained, VARTA must not:

- select a disputed CIN, ISIN, exchange scrip or operative delisting date;
- merge legal entities or predecessor/successor securities;
- infer physical-certificate-to-ISIN continuity;
- calculate a holder's entitlement or infer ownership, payment, extinguishment or legal dissolution.

Quarantine is a fail-closed data disposition. It is not a statement that the underlying issuer or security does not exist.

## Decisions

1. **CON-01 — ACC former-name discrepancy.** Keep both primary-source former-name observations separate. Do not select a canonical former name until certified ROC name-history resolves the conflicting SEBI filings. Required evidence: certified ROC/MCA name-history and original issuer filings.
2. **CON-02 — Frontline BSE scrip mismatch.** Do not select one BSE scrip or issuer/RTA route. Keep observed codes separate. Required evidence: authoritative BSE issuer/security master and issuer-specific current RTA mandate.
3. **CON-03 — CIN prefix conflict VFS-0120 / SEC-0011.** Keep L-prefix and U-prefix CIN observations separate. Required evidence: certified MCA CIN conversion/name-history and exact issuer filing.
4. **CON-04 — CSE listing status/date SEC-0015.** Preserve profile, database and notice observations as separate dated facts. Do not choose one date or claim an operative individual delisting date. Required evidence: operative individual CSE order/implementation and effective date.
5. **CON-05 — Hi-Tech Winding Systems / Gujarat Winding Systems.** Treat the name-change link as a research lead; quarantine legal-entity and ISIN continuity. Required evidence: original BSE notice, certified MCA/ROC name-change certificate, and separate ISIN/RTA continuity evidence.
6. **CON-06 — Suven Pharmaceuticals / Cohance Lifesciences.** Keep transferor, surviving listed issuer and merger/allotment observations distinct. Required evidence: certified ROC filings, operative scheme documents and issuer/depository allotment evidence.
7. **CON-07 — Naisargik Agritech competing ISIN.** Keep both candidate ISINs unassigned and separate. Required evidence: NSDL/CDSL issuer-security master, corporate-action lifecycle and primary exchange records.
8. **CON-08 — Interactive Financial Services / Ideaum security lifecycle.** Keep regional-exchange listings and later BSE/ISIN observations separate. Required evidence: original regional-exchange admission/exit and NSDL/CDSL or issuer/RTA continuity records.
9. **CON-09 — Infosys historical ISIN/face-value chain.** Keep each historical ISIN and face-value observation separate; do not combine quantities. Required evidence: NSDL/CDSL corporate-action history and issuer/depository conversion evidence.
10. **CON-10 — SecUR / Suumaya delisting chronology.** Preserve each NSE/BSE event, order, appeal/stay and later dissemination-board event separately. Required evidence: original BSE compulsory-delisting order and appeal/stay/revocation disposition.
11. **CON-11 — Ganesh Foundry BSE lifecycle.** Keep CSE listing and BSE scrip/delisting leads separate; do not assign a final BSE delisting date. Required evidence: original BSE suspension/delisting orders, current BSE status and issuer/depository/RTA crosswalk.

## Acceptance impact

- CON-12 (VFS-0105 identifier integrity) is separately CORRECTED/CLOSED based on the repository history.
- CON-01 through CON-11 are now explicitly QUARANTINED with a specific no-join boundary and primary-evidence requirement.
- The historical conflict disposition gate can be assessed as **DISPOSITIONED, NOT FULLY RESOLVED**.
- The 39-register row-level source freshness/provenance gate remains PARTIAL.
- Independent privacy, false-positive and accessibility reviews remain outstanding.
- Live published Finder acceptance must be assessed against the exact main SHA and deployment; CI success alone is not human independent review.
- Finder remains **NOT ACCEPTED** until all remaining mandatory gates pass or have an approved, documented disposition.

No issuer identity or security continuity has been invented or promoted to verified by this quarantine decision.
