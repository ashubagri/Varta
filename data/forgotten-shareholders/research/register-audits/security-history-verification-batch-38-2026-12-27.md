# Security-history verification batch 38 — 27 December 2026

## Scope
Updated three existing security-history records only: SEC-0081, SEC-0091 and SEC-0092 (SecUR Credentials Limited). No new rows, VARTA IDs or issuer-verification rows.

## Original primary documents inspected
1. **NSE Circular NSE/CML/65035, Circular Ref. 2164/2024, dated 12-Nov-2024**, original one-page PDF: https://nsearchives.nseindia.com/content/circulars/CML65035.pdf
   - Page 1 states trading suspension effective 13-Dec-2024 for non-compliance with Regulation 33 for two consecutive quarters.
   - It expressly provides that after 15 days, trading would be allowed on Trade-for-Trade (Z category) basis on the first trading day of every week for six months, subject to the stated compliance framework.
2. **NSE Circular NSE/CML/67608, Circular Ref. 0663/2025, dated 17-Apr-2025**, original one-page PDF: https://nsearchives.nseindia.com/content/circulars/CML67608.pdf
   - Page 1 identifies SecUR Credentials Limited, symbol SECURCRED, ISIN INE195Y01010.
   - It separately states suspension effective 21-Apr-2025 because the company was not found at its registered office and did not satisfactorily respond to NSE's show-cause notice.
3. **NSE CML68532 dated 13-Jun-2025** was located only as a reproduced copy hosted by SMIFS: https://www.smifs.com/files/downloads/638858410364606169_Discontinuation%20of%20weekly%20trading%20in%20Securities%20of%20Techindia%20Nirman%20Limited%20w.e.f.%20July%2001%2C%202025.pdf
   - The copy says SecUR's weekly Trade-for-Trade trading was discontinued effective 21-Apr-2025 due to CML67608. It is not represented as an official NSE archive copy.
4. Later NSE compulsory-delisting and Dissemination Board events remain supported by existing original NSE order/circular evidence recorded in SEC-0081: compulsory delisting effective 16-Oct-2026 and Dissemination Board availability effective 22-Dec-2026.

## Record-level findings
- **SEC-0081:** The apparent 2024-12-13 versus 2025-04-21 contradiction is reconciled as sequential events: initial Regulation 33 suspension with conditional weekly Z-category trading, followed by a separate later suspension for registered-office/show-cause non-response. Delisting and Dissemination Board events remain separate.
- **SEC-0091:** Expanded CML65035 scope to include its six-month conditional weekly Z-category trading provision and the later CML67608 event. No actual weekly trades or normal resumption inferred.
- **SEC-0092:** Reclassified chronology as reconciled at regulatory-event level using two original NSE circulars; retained CML68532 as reproduced-copy corroboration only and explicitly required official archive retrieval.
- No BSE status, appeal stay, exit payment, ISIN cancellation, legal dissolution, RTA, holder ownership or entitlement is inferred.
- SEC-0087 remains pending original BSE PDF inspection; failed retrieval is not treated as absence.

## Structural validation
- Security-history register: 139 data rows, 14 columns, 139 unique record IDs.
- Changed IDs: SEC-0081, SEC-0091, SEC-0092 only.
- Insertions: 0. Deletions: 0. Duplicate IDs: 0.
- No investor PII or restricted attachments copied.

## Repository safety
- Main SHA at pre-write refresh: bd012745047c529006a6ddcc92ec378c5cb03a49.
- Main security-history blob: ca838297681947502c68f41a8d002f989c260a27.
- Verification branch before batch: 90ba2ff3a1b2400c50d673acba98ba06f482642b.
- Register commit: e86a0df95ca66c5554e41e4e14bae45e830dad36.
- Main unchanged. No merge, rebase, force-push, deletion, history rewrite or deployment.
- PR #161 remains open and Draft.
- Exact-head Actions to be checked after audit commit; no CI result is claimed here.
