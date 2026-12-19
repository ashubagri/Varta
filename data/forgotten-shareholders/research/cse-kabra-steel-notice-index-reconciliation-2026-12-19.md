# Kabra Steel Products — CSE identity and notice-index reconciliation

**Research retrieved:** 19 December 2026  
**Repository base main:** `24c3cb8960ef3b5078800e030ebd2638a44e1df1`  
**Classification:** conflicting / partial; operative 2026 delisting notice not retrieved  
**Scope:** issuer-level evidence only. No investor names, addresses, PAN, folios, signatures, DP/client IDs or other investor data copied.

## Issuer identity observations

| Field | CSE legacy company detail | CSE current database |
|---|---|---|
| Issuer | KABRA STEEL PRODUCTS LTD | KABRA STEEL PRODUCTS LTD |
| CSE scrip | 21099 | 021099 |
| CIN | `L27109WB1983PLC036585` | not shown in database card |
| Initial listing | 30-Nov-1984 | 1984-11-30 |
| Trading/company status | SUSPENDED | Active |
| Listing-agreement compliance | non-compliant | not shown |

The legacy company detail also identifies UPSE under other exchanges where listed. That is an exchange-supplied observation only; it does not prove a current UPSE listing or an ISIN/security continuity bridge.

## Historical compliance evidence

CSE's 12 March 2014 “List of Suspended Companies” includes scrip 21099, KABRA STEEL PRODUCTS LTD, marked non-compliant. This establishes inclusion in that dated list, not an operative delisting order.

## 18 December 2026 delisting lead — not verified

A search-index representation of the CSE notices page returned a title “KABRA STEEL PRODUCTS LTD - DELISTING” dated 18/12/26. However, the live CSE notices page fetched on 19-Dec-2026 lists Kabra Marble (17/12/26), Saumya (15/12/26), Ellora/Vaxfab (15/12/26), Motorex and other notices, but **does not display Kabra Steel** in its extracted 2026 notice table (lines 108–122). The linked PDF was not exposed by that live page.

Therefore:
- retain 18-Dec-2026 as an unverified search-index lead only;
- do not classify Kabra Steel as delisted from this lead;
- retain the conflict between legacy SUSPENDED and current database Active;
- request/locate the issuer-specific operative notice through CSE's public notice channel or official exchange contact;
- do not infer successor security, shareholder entitlement or claim routing.

## Primary / official sources

1. **CSE legacy company detail, scrip 21099** — issuer name, CIN, initial listing date, SUSPENDED/non-compliant observation and UPSE cross-listing field. Retrieved 19-Dec-2026. URL: https://www.cse-india.com/listi/company/1040. Relevant section: Kabra Steel Products Ltd entry.
2. **CSE database page 1030** — current database card reports KABRA STEEL PRODUCTS LTD, code 021099, status Active and listing date 1984-11-30. Retrieved 19-Dec-2026. URL: https://www.cse-india.com/listi/database/1030.
3. **CSE database page 1020** — duplicate current database observation of the same issuer/code/status/date. Retrieved 19-Dec-2026. URL: https://www.cse-india.com/listi/database/1020.
4. **CSE, List of Suspended Companies**, dated 12-Mar-2014 — row 21099, Kabra Steel Products Ltd, non-compliant. URL: https://www.cse-india.com/upload/CSE%20Notices%20%26%20Circulars/2014/Notice120314.htm.
5. **CSE Notices & Circulars live index** — fetched 19-Dec-2026; extracted 2026 table lines 108–122 does not display Kabra Steel. URL: https://www.cse-india.com/cse_notice/notice.
6. **CSE search-index representation** — returned Kabra Steel delisting title/date but not an independently retrieved operative PDF. Search result URL resolves to the same notice index. Treat as a lead, not primary event proof.

No source-byte hashes are claimed because reproducible response bytes were not available in the retrieved web views.

## Quality and privacy checks

- Exact issuer name and CIN are transcribed from CSE legacy issuer detail.
- Scrip formatting difference (21099 vs 021099) is retained as source formatting, not treated as separate securities.
- Duplicate database page observation is deduplicated as one issuer observation with two source URLs.
- Legacy SUSPENDED and current Active are preserved as conflicting time/context observations; neither overwrites the other.
- Search-index delisting title is not promoted to a verified event without the operative PDF.
- Sensitive director/investor details displayed on the legacy page were excluded.
- Successor, ISIN, corporate actions, dividend/IEPF status, RTA and claim route remain unresolved/not checked.

## Cross-device handoff — 19 December 2026

- Latest main at branch creation: `24c3cb8960ef3b5078800e030ebd2638a44e1df1`.
- Previously open PR #87 (CSE lifecycle) merged as `f86911c8066fee5ee437edf8cbd5cd3581280967`.
- Previously open PR #88 (MCA importer resume hash fix) merged as `24c3cb8960ef3b5078800e030ebd2638a44e1df1`; its VARTA site-check run 50419674590 completed successfully.
- Main's latest candidate-refresh commit before these merges: `d172a5b6d49a96772a653d1d91cf3352a49ea36a`.
- This batch is isolated in `research/kabra-steel-notice-index-reconciliation-20261219`; one additive evidence file, no existing research or progress log overwritten.
- Next: obtain the actual Kabra Steel operative notice if publicly exposed; reconcile older PRs #76–#83 against current main; then prioritise actual annual reports and issuer-level IEPF-2 evidence for exact-CIN issuers.
- National MCA company-master import is still not proven complete. The OGD RoC-wise resource states data only through 3-Nov-2023 despite catalogue metadata update 13-Oct-2026: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data.
- GitHub main and pushed PR commits are the shared mobile/desktop record. Local uncommitted device drafts are not visible until pushed.
