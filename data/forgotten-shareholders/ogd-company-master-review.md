# MCA OGD Company Master lookup — 70-company cohort

**Research status:** Partial 60-row OGD candidate checkpoint reviewed on 17-Dec-2026; the latest importer attempt was cancelled before completion. This is not a completed 70-name lookup or a national master import.  
**Input cohort:** SEBI 14 September 1999 vanishing-companies notice starter cohort (70 issuer names).  
**Source:** Ministry of Corporate Affairs, Company Master Data, Open Government Data Platform India.  
**Catalogue:** https://www.data.gov.in/catalog/company-master-data  
**Resource ID:** 4dbe5667-7b6b-41d7-82af-211562424d9a

## Results — candidate-file reconciliation (checked 2026-12-17)

The repository candidate CSV was re-fetched and counted directly by its `match_status` field. It contains 60 rows for the 70-name input cohort:

| Result | Count |
|---|---:|
| Exact-name candidate — verify CIN and issuer identity | 1 |
| Alias-variant candidate — manual legal-identity review required | 30 |
| No match across conservative name variants — manual review required | 27 |
| API unavailable / no candidate returned | 2 |
| Candidate rows currently present | 60 |
| Starter-cohort names not represented in this partial file | 10 |
| Original SEBI starter cohort | 70 |

These are **candidate classifications, not verified legal identities**. The 30 alias candidates require primary-source CIN/name-history checks. A no-match result is not evidence that a company does not exist, was struck off, was delisted, or made no IEPF filing. The 10 names absent from this partial file are not negative search results.

### Latest OGD sync status — 17 December 2026

The latest inspected run is [50029422833](https://github.com/ashubagri/Varta/actions/runs/50029422833). Its API-key-presence check and authenticated OGD preflight passed, but the importer step was **cancelled** before completion. The workflow checkpoint contains 60 candidate rows; the status manifest records zero issuer rows processed by that run and two API-unavailable candidate rows. The file is therefore a partial checkpoint only, not a successful 70-name refresh.

At inspection, `ogd-sync-status.json` used the generic status `import_failed` while its `import_outcome` was `cancelled`. The workflow has since been corrected in commit `a24c8d459224244ead477e9727eca1b4f2a193da` to record future cancellations separately as `import_cancelled`; this code correction does not retroactively make the cancelled run successful.

The candidate rows carry source catalogue date `2026-10-13T09:47:32Z` and observation timestamps on 17-Dec-2026. The official resource page states that the underlying data are only up to **03-Nov-2023**; the catalogue update timestamp is not the underlying data vintage. No raw-response SHA-256 or complete national import is claimed. The 60-row partial cohort file must not be described as a current national company master.

A zero exact-name result is **not** evidence that a company does not exist. Name variants, historical legal names, punctuation, abbreviations, spelling differences, converted company names, and historical CIN changes require separate matching research.

## Exact-name candidate

| VARTA ID | SEBI notice name | MCA OGD company name | CIN | MCA company status | Listing status | Class | Registration date | ROC |
|---|---|---|---|---|---|---|---|---|
| VFS-0045 | PASHUPATI CABLES LTD. | PASHUPATI CABLES LTD. | U31300MH1994PLC076819 | Active | Unlisted | Public | 25-Feb-1994 | ROC Mumbai |

Additional returned fields: company limited by shares; non-government company; authorised capital ₹15,00,00,000; paid-up capital ₹6,70,82,000; state Maharashtra; industrial classification “Manufacturing (Machinery and Equipments)”.

**Assessment:** This is an exact-name legal-entity candidate supported by the MCA OGD Company Master response. It is not proof that the company is the same security referred to in the 1999 SEBI notice, nor proof of historical exchange admission, delisting, shareholding, IEPF transfer, or an individual investor's entitlement. The OGD field says “Unlisted”; this must not be rewritten as a historical exchange-status conclusion.

## Additional identity research added after the OGD lookup

The following leads are now recorded in `issuer-alias-evidence-register.csv` and `issuer-security-history.csv`:

| VARTA ID | Issuer lead | Evidence captured | Treatment |
|---|---|---|---|
| VFS-0001 | ACME SPINNERS LTD. / ACME SPINNERS LIMITED | MCA-hosted company list records CIN L01711KA1992PLC013218; SEBI notice prints the abbreviated issuer name. | Supported name/CIN association; exchange admission and security continuity still unverified. |
| VFS-0007 | ANKUSH FINSTOCK LIMITED | Issuer-originated 2017 BSE disclosure copy identifies CIN L65910GJ1993PLC019936 and scrip 531519. | Strong issuer/security lead; original BSE archive and current status still required. |
| VFS-0027 | HI-TECH WINDING SYSTEMS LIMITED / GUJARAT WINDING SYSTEMS LIMITED | 2025 issuer letter to BSE identifies the former name, CIN and scrip 541627. | Provisional archival provenance; original BSE notice and MCA name-change filing still required. |
| VFS-0032 | INTERACTIVE FINANCIAL SERVICES LIMITED | Issuer disclosure copy identifies BSE scrip 539692, ISIN INE064T01018 and CIN L65910GJ1994PLC023393. | Current issuer/security identity supported; continuity with the 1999 notice is a separate question. |
| VFS-0040 | MOON HOLDINGS & CREDIT LTD. / BIG STAR FILMS LIMITED | Both names appear together in the official SEBI notice entry. | Provisional legal-name relationship pending MCA name-history and exchange records. |

These records do not change the OGD exact-name result counts above. A name/CIN or issuer/security lead is not proof of historic listing, delisting, shareholder ownership, IEPF transfer or recovery entitlement. Mirror-hosted copies are explicitly identified and are not treated as original exchange-archive records.

### Further alias and delisting leads added

The evidence registers now also contain:

- **ACME SPINNERS:** the historic MCA-hosted list records the L-prefix CIN, while the current MCA OGD exact-name candidate uses the corresponding U-prefix CIN. A secondary MCA-data aggregator also lists both CIN forms. This supports a legal-entity/CIN-history lead, not a verified exchange listing or delisting.
- **INTERACTIVE FINANCIAL SERVICES:** a secondary market-data reference reports a subsequent name change to IDEAUM TECHNOLOGIES LIMITED on 14-Feb-2017 and associates the issuer with BSE scrip 539692 and ISIN INE064T01018. The MCA name-change filing and original BSE notice remain outstanding.
- **ANKUSH FINSTOCK:** a secondary market announcement reports inclusion in a BSE batch of 37 companies delisted effective 13-Jul-2022, scrip 531519. This remains provisional until the original BSE circular and operative order are obtained.

The 1999 SEBI notice is a public notice describing allegations and show-cause process; it is not itself a final finding of fraud or a substitute for issuer-specific exchange orders. <https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html>

### Further issuer-level leads

- **ANKUSH FINSTOCK:** a secondary market report identifies BSE scrip 531519 and reports a BSE delisting batch effective 13-Jul-2022. The original BSE order is still required.
- **NAISARGIK AGRITECH:** secondary market-data pages identify BSE scrip 531365 and ISIN INE360M01015; a separate SEBI ISIN-directory lead in the register has a conflicting ISIN. The conflict remains open pending original BSE security-master and delisting-order evidence.
- **KESAR GREENFIELD INTERNATIONAL:** a secondary data page identifies scrip 531967. SEBI's debarred-company list separately includes the company in a dated regulatory entry. A debarment entry is not a delisting order; the reported BSE delisting date remains provisional. <https://www.sebi.gov.in/pmd/debarredco.html>

## Research treatment

1. Preserve the original 70-company cohort unchanged.
2. Keep VFS-0045 as an official MCA OGD exact-name candidate, pending historical security/notice continuity checks.
3. Keep the 30 alias candidates, 27 no-match candidates, two API-error rows and ten cohort names absent from the partial file separately unresolved pending primary-source identity checks; do not mark them non-existent or dissolved.
4. Maintain the alias and security-history registers as separate evidence layers; do not overwrite the exact-name OGD result with an alias lead.
5. Continue CIN and historical-name matching, then retrieve original exchange notices, historic security masters, ISIN evidence and issuer/RTA records.
6. Do not infer shareholder ownership or recovery entitlement from company-master data.

## Attribution

Contains Ministry of Corporate Affairs Company Master Data, published on the Open Government Data Platform India under the Government Open Data License – India. MCA and OGD do not endorse VARTA. The lookup did not request or process shareholder personal data.


## 16 December 2026 — Ubuntu runner retest

The runner change from Windows to Ubuntu did not restore access to the OGD API. Push-triggered retest run [49742039127](https://github.com/ashubagri/Varta/actions/runs/49742039127) completed with failure. Its job logs show:
- API-key presence check passed (the key itself was not printed).
- DNS resolved `api.data.gov.in` and `data.gov.in`.
- TCP/TLS to `api.data.gov.in:443` was refused or timed out from the Ubuntu runner; `www.data.gov.in:443` was reachable.
- The authenticated preflight failed after retries, so the importer was skipped.
- The final status-manifest push was rejected because `main` advanced during the run. This is a separate Git push race and does not change the network diagnosis.

Therefore, no fresh OGD records were imported. The 70-row cohort remains unchanged and is not a national company-master import. Next acquisition path: retrieve the official catalogue resource ZIP through its public download route or use a human-completed CAPTCHA export; preserve raw bytes and SHA-256 before parsing. The official resource page states monthly granularity but underlying data only up to 03-Nov-2023; the 13-Oct-2026 catalogue update date is not the underlying data vintage: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data.
