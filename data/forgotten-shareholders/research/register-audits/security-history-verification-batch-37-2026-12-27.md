# Security-history verification batch 37 — 27 December 2026

## Scope
Updated two existing security-history records only: SEC-0080 (Suumaya Industries Limited) and SEC-0081 (SecUR Credentials Limited). No issuer-verification rows were repeated and no new record IDs were created.

## Primary document inspected
NSE Circular NSE/CML/78064, Circular Ref. 2330/2026, dated 18-Dec-2026:
https://nsearchives.nseindia.com/content/circulars/CML78064.pdf

The original one-page NSE PDF was inspected. It states that:
- SECURCRED — SecUR Credentials Limited; and
- SUULD — Suumaya Industries Limited
were moved to the NSE Dissemination Board effective 22-Dec-2026 and made available for buying and selling on that board, following compulsory delisting under the cited regulatory framework.

## Register changes
File: data/forgotten-shareholders/issuer-security-history.csv

- SEC-0080: added the NSE Dissemination Board event effective 22-Dec-2026; retained compulsory-delisting effective 16-Oct-2026 and prior suspension chronology.
- SEC-0081: added the same distinct post-delisting board event; retained the existing suspension-date chronology and other unresolved BSE/SAT/ISIN issues.
- The event is not described as restoration to regular listing or trading on the main board.
- No CIN, ISIN, RTA, ownership, payment or entitlement was inferred.
- Source URL added: https://nsearchives.nseindia.com/content/circulars/CML78064.pdf

## Structural validation
- Before: 139 data rows, 14 columns, 139 unique record IDs.
- After: 139 data rows, 14 columns, 139 unique record IDs.
- Changed IDs in this batch, compared with the pre-batch branch file: SEC-0080 and SEC-0081 only.
- Insertions: 0. Deletions: 0. Duplicate record IDs: 0.

## Repository safety and provenance
- Main baseline: bd012745047c529006a6ddcc92ec378c5cb03a49.
- Verification branch before this batch: 2873d8569cab46d02739c0a9ef351ea4db7a2136.
- Register commit: e04be9361646f38a90c32b4f4519508f488e0187.
- Main was not modified. No merge, rebase, force-push, deletion, history rewrite or deployment.
- The PR remains open and Draft. Following the register commit, comparison was 91 commits ahead and 1 behind main; merge base b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499.
- Exact-head CI must be checked after this audit commit; no test result is claimed in this note.

## Preserved critical correction
The Batch 28 correction remains on the verification branch: the NSE annual-report PDF previously attributed to Birla Corporation is actually BSL Limited (CIN L24302RJ1970PLC002266). Its ₹34,14,704.55 figure and related share data remain withdrawn from Birla Corporation on the verification branch. Main still contains the stale misattribution pending safe PR reconciliation; no direct main write was made.
