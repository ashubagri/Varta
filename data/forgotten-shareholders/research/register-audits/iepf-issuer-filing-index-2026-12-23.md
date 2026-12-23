# Individual register audit — iepf-issuer-filing-index.csv

**Audit date:** 23 December 2026 (IST)  
**Audited main baseline:** `2abf8e55d6421684673b796d724dd2ea0901536c`  
**Register:** `data/forgotten-shareholders/iepf-issuer-filing-index.csv`

## Structural reconciliation

- 164 data rows; 82 distinct VARTA IDs; exactly two form rows per ID: 82 IEPF-2 and 82 IEPF-4.
- No invalid form pairs and no exact duplicate full rows.
- All 164 rows have VARTA ID, issuer label, form type, financial-year label, CIN verification status, issuer-filing status, aggregate amount/share status, generic MCA service URL, evidence requirement and last-reviewed date.
- 28/164 rows (14 VARTA IDs) have issuer-specific disclosure title/URL/financial-year/evidence-class fields. The other 136 rows have those four issuer-specific fields blank.
- All rows link to the same generic MCA IEPF service page. That generic URL is guidance/access information, not evidence that any specific issuer filed IEPF-2 or IEPF-4.
- 0 rows are marked as a verified original MCA IEPF-2/IEPF-4 receipt. Existing statuses consistently retain “Not verified” and distinguish issuer annual-report evidence from original filing receipts.

## Evidence and access limitations

The public MCA IEPF services page and the current MCA V3 form descriptions were reviewed in the prior provenance audit. Current service workflow and form semantics must be distinguished from historic labels: Form IEPF-3 was merged into IEPF-4 in MCA V3; the generic service page does not prove any issuer-specific submission.

The register contains no investor-wise attachments, folio numbers, PAN, Aadhaar, DP/client IDs or shareholder names. No restricted investor-level data was requested, copied or bypassed.

## Audit conclusion

This register is an issuer/form-level **filing-status workqueue**, not a verified filing database. The 82 issuer IDs and 164 form rows are structurally consistent, but all 164 rows remain unverified as original MCA filings. The 28 annual-report/disclosure-linked rows are aggregate issuer evidence only; they do not substitute for MCA filing receipts. The 136 rows without issuer-specific source fields remain explicit research gaps. No IEPF-2/IEPF-4 filing, investor transfer, shareholder entitlement or recovery is inferred from the generic MCA URL.
