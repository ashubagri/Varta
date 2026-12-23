# Individual register audit — iepf-public-disclosures.csv

**Audit date:** 23 December 2026 (IST)  
**Audited main baseline:** `facbcfe8c72b61ba62f9d350a5040c1ca583185a`  
**Register:** `data/forgotten-shareholders/iepf-public-disclosures.csv`  
**Scope:** issuer-level IEPF/dividend disclosure examples only. No investor-wise lists, folios, names or account identifiers were copied.

## Structural reconciliation

- 23 data rows; 23 populated source titles; 23 distinct HTTPS source URLs; 0 exact duplicate full rows.
- 17 distinct issuer-name labels and 17 VARTA IDs. These are labels/IDs in the dataset, not an independently verified unique-legal-issuer denominator.
- Publication dates span 2-Sep-2022 to 17-Dec-2026. Financial/report periods differ; there is no single common source vintage.
- The register contains distinct evidence types: historical no-IEPF-applicability statements, issuer annual-report transfer statements, aggregate IEPF balances, pre-transfer notices, due-date schedules and an IEPF-2 filing statement. These are not interchangeable and none proves an individual shareholder's entitlement or payment.

## Source-access pass

All 23 source URL targets were individually submitted to the web document reader on 23-Dec-2026. Twelve returned readable document content; eleven returned an access error or verification/interstitial response. A reader error is recorded as **not independently retrievable in this pass**, not as proof that the source URL is dead. No login, CAPTCHA or restricted investor attachment was accessed or bypassed.

Readable examples directly inspected include the Frontline FY2023-24 annual report, Gujarat Winding FY2024-25 annual report, Jullundur Motor Agency FY2025-26 annual report, UltraTech's May-2026 pre-transfer letter, Akshar Spintex and Sandesh FY2025-26 annual reports, the NSE-hosted newspaper PDF carrying the Cohance notice, Ponni Sugars & Chemicals, BSL and Infosys FY2025-26 annual reports. Several other links remain reader-inaccessible or anti-bot challenged and need issuer/exchange-side retrieval for full document-level confirmation.

## Corrections and row-level safeguards

1. **Cohance Lifesciences — VFS-0129, FY2026-27:** the previous URL pointed to an IREDA-hosted PDF that does not contain the Cohance notice. It has been replaced with the NSE archive PDF `https://nsearchives.nseindia.in/corporate/IREDAEQ_18122026132723_SignedNoticeNewspapeAdvertisementCovering.pdf#page=3`. The document itself identifies Cohance Lifesciences Limited, CIN L24299MH2018PLC422236, and its 17-Dec-2026 notice. It states that FY2019-20 interim-dividend shares are liable for transfer after 19-Mar-2027 and asks concerned shareholders to claim by 05-Mar-2027. This is a future/pre-transfer notice, not evidence that transfer has occurred. The source is an NSE-hosted newspaper advertisement PDF; the cover filing is IREDA's filing, while the newspaper page contains the Cohance notice. The issuer-specific notice text, not the cover-letter issuer, is the evidence for this row.
2. **Vipul Organics — OUT-2026-001:** the NSE archive PDF has a Powerica cover filing, but its attached Financial Express newspaper page contains the distinct Vipul Organics notice. The notice itself identifies Vipul Organics Limited and CIN L24100MH1972PLC015857, is dated 02-Dec-2026, and gives 01-Mar-2027 as the shareholder action deadline. The row's source is therefore retained; the evidence note explicitly distinguishes the attached newspaper notice from the cover-filing issuer. This is not a completed IEPF transfer.
3. **Frontline Financial Services — VFS-0021:** the FY2023-24 annual report was readable and its exchange-submission cover identifies BSE code 531685 and the 09-Oct-2024 submission. The IEPF statement is historical issuer reporting only; it does not prove the absence of older IEPF filings or transfers.
4. **Gujarat Winding Systems — VFS-0027:** the FY2024-25 annual report was readable; the submission and company heading identify Gujarat Winding Systems Limited, formerly Hi-Tech Winding Systems Limited. The report's Section 125 statement is not proof of no historic transfer.
5. **Jullundur Motor Agency — VFS-0124:** the NSE-filed annual report was readable. It supports issuer-reported aggregate transfers and a year-end unclaimed suspense position, not any individual holder's transfer.
6. **UltraTech — VFS-0126:** the May-2026 issuer letter is readable and confirms that it is a pre-transfer communication. A passed deadline in that notice does not establish that the later transfer completed.

## Audit conclusion

The 23-row register is now individually source-access assessed, but **not fully source-verified**: 11 URLs remain reader-inaccessible/verification challenged, and accessible documents have been checked selectively for issuer, document type, notice/report date and stated limitation rather than every extracted fact on every page. Preserve those limitations in the UI. Do not label every row as primary-verified merely because a URL is populated. No holder-level ownership, transfer, payment or claim entitlement is inferred.

## Next evidence work

- Obtain the 11 reader-inaccessible documents from issuer/exchange-hosted routes where available and compare their document identity/page references.
- Re-check all row-specific claims against exact report pages before promoting any evidence status.
- Keep MCA IEPF-2/IEPF-4 receipt verification separate from issuer annual-report statements and pre-transfer newspaper notices.
