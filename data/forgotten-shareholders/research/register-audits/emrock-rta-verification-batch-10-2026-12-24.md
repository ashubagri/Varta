# Emrock FY2025-26 issuer/RTA verification — batch 10

**Review date:** 2026-12-24  
**Repository:** `ashubagri/Varta`  
**Base main SHA:** `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
**Working PR:** [#142](https://github.com/ashubagri/Varta/pull/142) — Draft  
**Working branch:** `research/emrock-reviewed-coverage-rows-2026-12-24`

## Primary-source finding

The issuer's 32nd Annual Report (FY2025-26), dated 05-Sep-2026, identifies **Emrock Corporation Limited**, CIN **L41001GJ1994PLC168513** (p.4), and identifies **Accurate Securities & Registry Private Limited** as its Registrar and Share Transfer Agent (p.9). The same page publishes the RTA's address, telephone and email.

- Annual report, issuer identity/CIN: https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf#page=4
- Annual report, RTA/contact disclosure: https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf#page=9
- Issuer annual-reports index: https://emrockgroup.com/annual-reports/

The report records BSE scrip code 531676 (p.47). The evidence is an issuer-published disclosure for the FY2025-26 report period. It does **not** establish the RTA appointment's start/end dates, guarantee no subsequent change, verify an original MCA IEPF-2/IEPF-4 filing, or establish any shareholder's entitlement. Reconfirm the current appointment before dispatch. No investor personal data has been captured.

## Register changes

1. Updated the VFS-0018 row in `issuer-rta-contact-directory.csv` with issuer legal name, CIN, Accurate RTA identity, issuer-published contact route, page-specific evidence URLs, review date and scope caveat.
2. Added RTA-0007 to `issuer-rta-evidence.csv` with source date, retrieval date, report-period evidence status and explicit limits.
3. The two VFS-0018 annual-report rows for FY2024-25 and FY2025-26 are already reviewed in this PR's issuer-year register change; FY2021-22 to FY2023-24 remain unchecked.

## Reconciled branch counts (not yet main)

At the current PR #142 branch head after these changes:

| Register | Count |
|---|---:|
| Annual-report workqueue rows | 352 |
| Annual-report rows still `Not yet checked` | 329 |
| Rows without a document URL | 334 |
| Issuer/RTA directory rows | 71 |
| Verified issuer/RTA routes | 3 |
| Pending issuer/RTA routes | 67 |
| Conflict — hold | 1 |
| Detailed issuer/RTA evidence rows | 7 |

These counts reconcile to the user's stated backlog. Main has not been changed; the improvements are isolated in Draft PR #142 and are not production data until reviewed and merged.

## Verification limits and next steps

- Original IEPF-2 and IEPF-4 filing receipts remain unverified for this issuer chain.
- The annual-report workqueue still has 329 unchecked rows and 334 missing document URLs.
- 67 issuer/RTA routes remain pending; the single contact conflict remains on hold.
- Continue in small source-backed batches, prioritising issuer identity/CIN first, then annual reports and current issuer/RTA disclosures. Do not convert missing documents or portal access barriers into negative filing conclusions.
- Run exact-head data validation and CI after the batch is complete; keep the PR Draft and do not merge or deploy without explicit approval.
