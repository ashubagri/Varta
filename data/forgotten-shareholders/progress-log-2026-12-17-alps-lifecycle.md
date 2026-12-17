# VARTA execution log — 17 December 2026: Alps Motor Finance primary lifecycle evidence

## Issuer reviewed

- VARTA ID: `VFS-0004`
- Historical notice name: `ALPS MOTOR FINANCE LTD.`
- Candidate legal name: `ALPS MOTOR FINANCE LIMITED`
- Candidate CIN already recorded in the issuer verification register: `L65923DL1987PLC027305`
- BSE scrip already recorded: `538423`

## New primary-source observations added

Three dated observations were added as separate records to `issuer-security-history.csv`:

1. **SEC-0097 — NSDL issuer-details snapshot (31-May-2020).** The NSDL May-2020 issuer-details search extract identifies ALPS MOTOR FINANCE LIMITED with ISIN `IN8729P01021`, equity shares, face value ₹1, and Listed / Suspended status. It gives 25-Jul-2014 as the allotment/listing date. This is preserved as a dated depository-directory observation, not an asserted current ISIN.
2. **SEC-0098 — SEBI exchange chronology.** SEBI WTM order `WTM/SM/IVD/ID2/9475/2020-21` states that the company was earlier listed only on the Delhi Stock Exchange and subsequently listed on BSE on 06-Jun-2014. The order does not itself provide a DSE scrip/ISIN crosswalk.
3. **SEC-0099 — BSE trading suspension.** A BSE-hosted S&P BSE Indices press release dated 24-Aug-2015 states that BSE scrip 538423 was suspended from trading effective 26-Aug-2015 for surveillance measures. This is a suspension event, not a delisting event.

## Identifier conflict deliberately left open

Secondary market directories report a different ISIN, `INE729P01022`, for BSE scrip 538423. The NSDL May-2020 issuer-details snapshot reports `IN8729P01021`. No primary NSDL/CDSL/BSE lifecycle document linking, replacing or cancelling one identifier in favour of the other has yet been captured. The records are therefore not merged into a continuous security chain.

A secondary regulatory index reports a compulsory-delisting event dated 22-Aug-2024 and an effective date of 26-Aug-2024 for BSE scrip 538423. This has **not** been promoted to a verified primary delisting record in this update; the original BSE delisting notice/order and issuer-specific public notice remain required.

## Workqueue status — unchanged by this issuer-history research

- Annual reports: 10 of 350 issuer-period rows reviewed; 340 remain not yet checked. This update reviewed no annual report and changes none of those counts.
- IEPF-2 / IEPF-4: 0 of 140 issuer-specific original MCA filing histories verified. Annual-report disclosures and public pre-transfer notices remain separate evidence types. MCA's data framework classifies the bulk IEPF-2 and IEPF-4 datasets as restricted CAT-3; do not scrape or reproduce investor-wise data.
- National company master: the latest recorded candidate file contains 60 candidate rows, but the last OGD importer run (GitHub Actions run 50029422833) was cancelled at the query/import step after preflight and connectivity diagnostics. The run checkpointed no issuer rows as successfully processed. No national import is claimed.
- The OGD Company Master resource page states its underlying records are up to 03-Nov-2023, while the catalogue metadata shows an update date of 13-Oct-2026. These are different dates and must not be conflated.

## Next evidence gates for VFS-0004

1. Obtain the original BSE compulsory-delisting order/notice and public exit-offer notice; record order date, effective date, applicable regulation and valuation/exit process only from that source.
2. Obtain official NSDL and CDSL issuer/ISIN lifecycle records to reconcile `IN8729P01021` and `INE729P01022`.
3. Obtain DSE listing/admission and exit records to identify the earlier DSE security and determine whether any formal migration/corporate action connected it to the BSE security.
4. Confirm the current issuer/RTA route using dated issuer or official RTA evidence.
5. Review annual reports only after locating the actual report PDF and inspecting the relevant sections. No annual-report or IEPF filing status is inferred from the lifecycle evidence above.

## Source URLs

- NSDL May-2020 Issuer Details: https://nsdl.co.in/downloadables/Issuer%20Details%20May%202020.pdf#page=177
- SEBI WTM order: https://www.sebi.gov.in/sebi_data/attachdocs/oct-2020/1603815603403_2.pdf#page=2
- BSE-hosted S&P BSE Indices press release: https://www.bseindia.com/downloads/SPDJ_ANN/MediaReleasePDF/Media_Release_SP_BSE_Indices_Exclusion_20150824.pdf#page=1
- MCA Company Master OGD resource: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- MCA IEPF data services and access information: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html

## Interpretation boundary

These observations improve the public issuer/security chronology only. They do not establish the status of any individual's shares, ownership, entitlement, exit-offer participation or recoverable amount. No personal shareholder data were accessed or published.


## Normalized exchange lifecycle batch — ALPS Motor Finance Ltd (VFS-0004)

Two additional source-backed events were added to `exchange-lifecycle-events.json`:

- **XLE-0023 — BSE listing admission, 06-Jun-2014.** SEBI's WTM order states that ALPS was previously listed only on the Delhi Stock Exchange and subsequently listed on BSE on 06-Jun-2014 (PDF page 2, paragraph 2). The record is an issuer-level listing admission only; the cited paragraph does not identify the BSE scrip code or ISIN and does not prove migration/conversion of the DSE security.
- **XLE-0024 — BSE trading suspension, effective 26-Aug-2015.** The S&P BSE Indices press release dated 24-Aug-2015 identifies BSE stock code 538423, cites BSE Notice No. 20150821-35 and states that the scrip was suspended from trading effective 26-Aug-2015 for surveillance measures. This is recorded as a trading suspension, not a delisting or permanent cancellation.

Primary sources:
- SEBI WTM order: https://www.sebi.gov.in/sebi_data/attachdocs/oct-2020/1603815603403_2.pdf#page=2
- BSE-hosted S&P BSE Indices press release: https://www.bseindia.com/downloads/SPDJ_ANN/MediaReleasePDF/Media_Release_SP_BSE_Indices_Exclusion_20150824.pdf#page=1

The feed now contains 24 normalized events across 7 issuers (previously 22 across 6). No ISIN continuity was inferred. The separate NSDL/secondary ISIN conflict and the 2024 compulsory-delisting effective date remain unresolved pending original primary lifecycle documents. No annual-report or IEPF status was changed by this work.

A regression test checks both events, dates, source provenance, suspension-versus-delisting interpretation and coverage counts. Full Python, static-site and browser validation must pass on the PR head before merge.
