# VARTA Forgotten Shareholders — execution delta
**Date:** 16 December 2026 (IST)  
**Repository:** `ashubagri/Varta`

## Work executed in this session

### 1. MCA OGD pipeline retest
- Verified the Ubuntu-runner recovery commit: `8c8e8bedb6c825746a41651eb80240a4263630bd`.
- GitLab mirror for the runner-recovery commit completed successfully: run [49742159286](https://github.com/ashubagri/Varta/actions/runs/49742159286).
- VARTA site checks completed successfully: run [49742159066](https://github.com/ashubagri/Varta/actions/runs/49742159066).
- The actual MCA sync retest **failed**: [run 49742039127](https://github.com/ashubagri/Varta/actions/runs/49742039127).
- Job logs confirm the API secret is configured, DNS resolves, but TCP/TLS to `api.data.gov.in:443` is refused or times out even from Ubuntu. `www.data.gov.in:443` succeeds. The authenticated OGD query was never completed; the importer was skipped.
- The status-manifest commit at the end of that run was also rejected because the remote `main` branch advanced during the job (`fetch first`). This is a separate commit-race issue; the workflow already has a concurrency group, but a push/rebase retry is still needed for status writes after unrelated concurrent commits.
- Conclusion: changing Windows to Ubuntu did not restore API access. This is not evidence of an invalid API key. No fresh company-master data, dataset vintage, raw file hash, or new candidate rows were obtained. Existing 70 rows remain the old starter cohort, not a national MCA import.

### 2. Official-source discovery
- MCA's official OGD resource page advertises the RoC-wise Company Master resource with monthly granularity and fields including CIN and CompanyName. The page says the underlying data is only up to **03-Nov-2023**; its catalogue update date of **13-Oct-2026** must not be mistaken for the underlying data vintage: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- MCA's official STK-7 archive search listing advertises a 07-Dec-2026 ROC-C-PACE batch described as 1,210 companies across 31 states. The landing page is not retrievable by the current page reader, so no file bytes, SHA-256, row count or CIN validation were obtained: https://www.mca.gov.in/content/mca/global/en/data-and-reports/rd-roc-info/companies-struck-roc.html
- The MCA homepage reports 4,938 company strike-offs in November 2026 and 2,223,344 active companies as of 30-Nov-2026. These are aggregate KPIs only, not issuer-level records: https://www.mca.gov.in/

## Current cohort and work queues
- 70-name starter cohort: 1 exact-name candidate, 34 alias candidates, 35 unresolved no-match candidates. None of these counts is a count of fully verified historical issuer identities.
- Annual-report queue: 350 issuer-periods; 10 reviewed, 5 access-restricted, 335 not yet checked (per current work log snapshot).
- IEPF index: 140 issuer/form checks; no new original issuer-specific IEPF-2/IEPF-4 filing evidence was added in this session.
- No investor-wise IEPF-4 data was accessed or published.

## Immediate next steps
1. Replace the OGD API dependency with a permitted acquisition route: retrieve the official catalogue ZIP/resource through its public download path or use a human-completed CAPTCHA export where required; preserve raw bytes, URL, retrieval time, SHA-256 and data vintage before parsing.
2. Fix the workflow status-manifest push race with a bounded fetch/rebase/retry or a dedicated status branch/commit strategy; do not conceal a failed sync.
3. Continue independent issuer-level BSE/NSE primary-order and identity research while MCA API access is blocked.
4. Keep the 70-company cohort, 350 annual-report checks and 140 IEPF checks explicitly unresolved until primary evidence is captured.

## Evidence and safety boundaries
- A company strike-off is not an exchange delisting.
- A procedural suspension circular is not an issuer-specific suspension order.
- A missing search result is not proof of non-existence or no filing.
- No investor names, folios, PAN/Aadhaar, bank details, addresses, DP IDs or certificate images are included.


## Workflow reliability repair
- Updated `.github/workflows/ogd-company-master-sync.yml` so both the candidate-file commit and the status-manifest commit run `git pull --rebase origin main` before pushing. This addresses the observed non-fast-forward rejection when another commit lands during the scheduled job.
- Commit: `7b4a83576ac43bfd822df14a7fd9e7c88679bd0c`.
- This does not solve the independent OGD API network block. The push-triggered retest must confirm that the status manifest is committed even when the OGD preflight fails.


## Exchange evidence batch — 16 December 2026

### Four issuer-specific NSE compulsory delistings upgraded
The following rows were added to `delisting-evidence-register.csv` and their corresponding rows in `nse-delisting-committee-order-index.csv` were upgraded from index-only leads to primary issuer-specific exchange evidence:

| Issuer | NSE symbol | ISIN | Operative delisting date | Primary exchange evidence |
|---|---|---|---|---|
| Poddar Housing and Development Limited | PODDARHOUS | INE888B01018 | 16-Oct-2026 | NSE committee order, NSE CML76832 circular and NSE CML77524 dissemination-board circular |
| Varanium Cloud Limited | CLOUD | Not confirmed from the retrieved official page | 22-Apr-2026 | NSE CML73740 delisting circular and CML74330 dissemination-board circular |
| Penta Gold Limited | PENTAGOLD | INE175Y01012 | 25-Jul-2025 | NSE committee order, CML69182 delisting circular and 02-Sep-2025 final public notice |
| S.S. Infrastructure Development Consultants Limited | SSINFRA | INE182Z01015 | 25-Jul-2025 | NSE committee order, CML69182 delisting circular and 02-Sep-2025 final public notice |

The two 2025 final public notices publish fair values of ₹18.19/share (Penta Gold) and ₹33.50/share (S.S. Infrastructure). Those are published exit valuations only; they do not prove that any particular shareholder was paid. No promoter names, addresses or other personal data were copied. The Varanium order-index date is recorded as 23-Mar-2026 while the PDF filename indicates 16-Apr-2026; that document-date discrepancy remains flagged rather than silently harmonised.

### New official source coverage
- NSE Delisting Committee index currently yields 30 issuer-order index entries in the repository; index presence is only an order retrieval lead unless the operative order and final notice are checked.
- MSEI official page exposes a dated 30-Sep-2026 delisted-companies XLSX. The official download URL was captured, but the workbook binary could not be downloaded in this run; raw-file hash and row counts are therefore not claimed.
- SEBI Annual Report 2025-26 Table 4.8 was added as an aggregate benchmark: FY2025-26 delisted scrips — BSE 60, NSE 13, MSEI 8. These are aggregate counts, not issuer-level records.

### Queue accounting after this batch
- Delisting evidence register: 17 event records total, including four new primary NSE issuer events; several older records remain provisional, partial or index-only.
- NSE Delisting Committee order index: 30 issuer rows; four now have issuer-specific operative evidence linked.
- Annual-report issuer-period queue: 350 rows — 10 reviewed, 5 restricted, 335 not yet checked.
- IEPF issuer/form queue: 140 rows — all 140 remain “Not verified; no issuer-specific original filing captured” in the current index snapshot.
- MCA OGD company-master import: still failed. The API key presence check passes, but GitHub Ubuntu runner reports connection refused / no route to host to `api.data.gov.in:443`; import skipped and no new raw rows obtained. See [run 49742739801](https://github.com/ashubagri/Varta/actions/runs/49742739801). The status-manifest commit step succeeded after `git pull --rebase`, confirming the non-fast-forward push-race repair worked in this retest.

### New commits in this research batch
- `836fa77cde7e63bd260d31e01fb2374d04afa41d` — four NSE delisting events added.
- `1dbeb1515f684c775aeba319543d6424ff412d15` — corrected S.S. Infrastructure order PDF reference.
- `1f5160797cf966e789c3da4c0033d21973417528` — NSE, MSEI and SEBI aggregate sources added.
- `e4e985638bebeb1fdb1664a7aadeb94d0560aed3` — four NSE order-index rows upgraded.

## Completion assessment
This is measurable progress, not project completion. The national MCA dataset is not imported; the 70-company identity cohort remains partially unresolved; the BSE/NSE/CSE historical universe is not fully reconciled; 335 annual-report periods remain unchecked; and all 140 IEPF issuer/form checks remain unverified. The four newly documented NSE delistings must not be used to infer individual investor entitlement, IEPF transfer or payment.


## Additional primary NSE evidence — two more issuers

Two additional rows were added to the issuer event register and their order-index rows were upgraded:

| Issuer | NSE symbol | Operative delisting date | Evidence |
|---|---|---|---|
| Jindal Cotex Limited | JINDCOT | 11-Nov-2024 | NSE Delisting Committee order (09-Oct-2024), NSE CML64876 delisting circular, NSE CML67280 dissemination-board circular, and MSEI circular MSE/LIST/16263/2024 confirming its platform suspension from the same effective date |
| Soni Soya Products Limited | SONISOYA | 05-Jul-2024 | NSE Delisting Committee order, NSE 34th Final Public Notice (05-Aug-2024) and NSE CML63287 dissemination-board circular reference; published fair value ₹24.91/share |

The Soni Soya final public notice includes personal promoter details; VARTA captured only the company, operative date and fair value, and excluded all names/addresses. The direct NSE archive copy of CML63287 could not be independently opened in this retrieval; the delisting date and fair value are supported by the NSE order and final public notice. Treat the Dissemination Board movement as a separately sourced status event, not a payment or entitlement finding.

### Updated counts
- Delisting evidence register: 19 issuer/event rows total; six issuer-specific primary NSE delisting events newly added in this session (Poddar Housing, Varanium Cloud, Penta Gold, S.S. Infrastructure, Jindal Cotex, Soni Soya).
- NSE committee-order index: 30 issuer rows; six have been upgraded with operative issuer-level evidence.
- Public page now displays the six-event sample and links to the downloadable issuer event register, NSE order index and official-source register.
- Automated evidence tests now cover unique event IDs, HTTPS source links, evidence limitations and the six issuer dates/symbols.


### Provenance correction
The Soni Soya event is supported for the 05-Jul-2024 delisting date and ₹24.91/share fair value by the primary NSE Delisting Committee order and NSE 34th Final Public Notice. The CML63287 Dissemination Board reference (reported move date 12-Aug-2024) was found through a secondary reproduction; the direct NSE archive PDF was not independently retrieved. The issuer register and NSE order-index row now explicitly distinguish this secondary lead from the primary delisting evidence. The public page links only the primary order/final notice for Soni Soya.
