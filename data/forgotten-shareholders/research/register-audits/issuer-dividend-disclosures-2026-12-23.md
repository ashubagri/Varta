# Individual register audit — issuer-dividend-disclosures.csv

**Audit date:** 23 December 2026 (IST)  
**Audited main baseline:** `6544d17b391b7ce8eafd25af95e3c1e05d947ffd`  
**Register:** `data/forgotten-shareholders/issuer-dividend-disclosures.csv`

## Structural reconciliation

- 46 disclosure rows; 24 distinct issuer-name labels; 37 distinct source URL targets; 0 exact duplicate full rows.
- All 46 rows contain an issuer name, disclosure date, source title, source URL, evidence status and an `unpaid_amount` field value. A value of “Not stated” is not a numeric amount.
- Seven rows have no transfer_due_date. This is legitimate for disclosures that report no transfer date, a completed transfer, no dividend or an unresolved future date; it is not a zero balance.
- The register mixes annual-report aggregate balances, completed IEPF transfer statements, future/pre-transfer notices, dividend recommendations, approved-and-paid aggregate dividends, and no-IEPF-applicability statements. These evidence classes must not be collapsed into one “unclaimed amount” total.
- The 46 rows are issuer-level disclosure examples, not 46 unique companies or shareholder records.

## Source-access pass

All 37 distinct URL targets in the current register were attempted on 23-Dec-2026. Eighteen returned readable document/page content; nineteen returned an access error or verification/interstitial response. Reader errors are recorded as **not independently retrievable in this pass**, not as proof that the source is dead. No login, CAPTCHA or restricted investor attachment was accessed or bypassed.

Readable source examples include:
- Akme Fintrade's NSE filing dated 06-Oct-2026 and attached 05-Oct-2026 shareholder notice, confirming the pre-transfer notice and its issuer identity.
- Frontline Financial Services FY2023-24 annual report and FY2024-25 annual report mirrored from BSE filings; both identify the issuer and CIN L65910GJ1991PLC016289 and support the reported no-dividend / Section 125 statements for their respective periods.
- Gujarat Winding Systems FY2024-25 annual report filed with BSE; confirms the current/old legal-name relationship and CIN, but is not a no-dividend/IEPF transfer receipt for any individual.
- Charms Industries FY2021-22, FY2022-23, FY2023-24 and FY2024-25 annual reports; these establish issuer identity and reporting vintage. FY2025-26 annual report URL was reader-inaccessible in this pass.
- TBZ — The Original official investor page and Orient BlackSwan official shareholder-information page; these are issuer website landing pages, not proof of any individual transfer.
- Jullundur Motor Agency FY2025-26 annual report and 12-Nov-2026 NSE board outcome; these support aggregate unclaimed dividend balances, future transfer due dates, dividend approval/payment month and the exact record date. Exact individual payment status remains unavailable.
- UltraTech's issuer-hosted letter and other accessible issuer/exchange annual reports already referenced in the register.

## Corrected source link

**DIV-0040 — Cohance Lifesciences, FY2019-20 interim dividend pre-transfer notice:** the prior URL pointed to an IREDA-hosted PDF that does not contain the Cohance notice. The row now points to the correct NSE-hosted Business Standard newspaper PDF:
`https://nsearchives.nseindia.com/corporate/IREDAEQ_18122026132723_SignedNoticeNewspapeAdvertisementCovering.pdf#page=3`
The newspaper page (printed page 22) identifies Cohance Lifesciences Limited, CIN L24299MH2018PLC422236, and its notice dated 17-Dec-2026. It states that FY2019-20 interim-dividend shares are liable for transfer after 19-Mar-2027 and asks concerned holders to claim by 05-Mar-2027. This is a future/pre-transfer notice, not evidence that a transfer has occurred. The source is an NSE-hosted newspaper advertisement PDF; the IREDA cover filing and the Cohance issuer notice reproduced within the newspaper page must be distinguished.

## Audit conclusion

The 46-row register is individually source-access audited, but not fully source-verified: 19 URL targets remain reader-inaccessible/verification challenged, and not every extracted amount/date has been independently rechecked against the exact report page. The corrected Cohance link is recorded. Preserve “Not stated” as distinct from zero, keep the seven blank transfer dates explicit, and do not infer holder-level entitlement or completed transfer from an annual-report balance or future due date.
