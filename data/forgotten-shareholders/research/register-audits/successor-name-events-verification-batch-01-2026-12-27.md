# Successor/name-event verification — Batch 01 — 27-Dec-2026

## Scope
Existing configured record NAME-0004 only. No new issuer cohort or event ID was created. The historical 2006 ACC name-change event remains distinct from the later registered-office transfer and the subsequently sanctioned amalgamation.

## Primary document inspected
- ACC Limited Regulation 30 disclosure dated 18-Dec-2026 with attached NCLT Ahmedabad order, CP(CAA)/47(AHM)2026 in CA(CAA)/33(AHM)2026:
  https://nsearchives.nseindia.com/corporate/ACC_1_18122026182145_ACC_Disclosure_NCLT_Order.pdf

## Findings
1. NCLT Ahmedabad pronounced the sanction order on 18-Dec-2026 for amalgamation of ACC Limited (transferor) into Ambuja Cements Limited (transferee).
2. Appointed Date is 01-Jan-2026. The issuer disclosure expressly says the Scheme becomes effective only after completion of the steps under the Scheme and that exchanges will be updated once effective.
3. The order states ACC will be dissolved without winding up only upon the Scheme becoming effective. It directs filing the certified order and Scheme with the ROC in e-Form INC-28 within 30 days of receipt of the certified order.
4. The order provides 328 fully paid Ambuja Cements shares for every 100 fully paid ACC shares held by eligible ACC equity shareholders other than Ambuja, as on the Record Date. No Record Date is stated in this order.
5. The order independently states ACC's registered-office shift from Maharashtra to Gujarat took effect on 18-Mar-2024. This is a separate chronology item from the 01-Sep-2006 legal name change.
6. No effective date, ROC completion, exchange trading approval, Record Date, individual share allotment, ownership or entitlement is inferred. The merger_effective_date field remains blank pending a subsequent issuer/exchange/ROC effectiveness document.

## Register change
- File: data/forgotten-shareholders/company-name-successor-events.csv
- Existing ID changed: NAME-0004 only.
- Source title and URL now include the 18-Dec-2026 ACC disclosure/NCLT order.
- Review note records the separate later amalgamation and registered-office chronology without changing the 2006 name-change effective date or event type.
- varta_reviewed_on: 2026-12-27.
- No new rows, no renumbering, no deletion.

## Structural validation
- Before: 14 data rows, 19 columns, 14 unique event IDs.
- After: 14 data rows, 19 columns, 14 unique event IDs; changed ID set versus main: NAME-0004 only. No duplicate keys, insertions or deletions.
- Expected changed ID set: NAME-0004 only.

## Repository safety
- Main baseline before work: bd012745047c529006a6ddcc92ec378c5cb03a49.
- Verification branch before register update: 56ad8eac76f6876b6ebfaed7ea336cd86a88410a.
- Register commit: 588263a2f55dea2c95779e723c41eece74853266.
- Audit commit: 7fe7ea6356f3e0cb11231292e39aa0a67b0abb7b.
- Main remained bd012745047c529006a6ddcc92ec378c5cb03a49; after the two commits, the branch compares 89 commits ahead and 1 behind main. The PR remains open and Draft.
- Main was not modified. No merge, rebase, force-push, deletion or deployment.
- Exact-head CI lookup after the audit commit: VARTA site checks run 52007494396 is in progress; push-triggered GitLab mirror run 52007488869 is queued; no pull_request run was returned. No test pass is claimed.
