# Individual Wealth Finder — 11:45 IST alias evidence audit

Repository: https://github.com/ashubagri/Varta  
Main SHA before handoff: `48dfa146fea3daba7236241472668595ebc45e48`

## Work completed

- Individually assessed all 14 rows in `issuer-alias-evidence-register.csv` across 6 VFS identifiers. These are 14 relationship records, not 14 issuers.
- Updated ALIAS-0006 to distinguish the surviving listed Suven Pharmaceuticals Limited (renamed Cohance Lifesciences Limited) from the unlisted Cohance Lifesciences Limited transferor that merged into it.
- Primary documents support the surviving listed issuer's name change effective 2025-05-07, the exchange name/symbol change effective 2025-05-19, and retention of listed equity ISIN `INE03QK01018`.
- The 2023 SEBI offer document records pre-change Suven CIN `L24299TG2018PLC128171`; the 2025 MCA name-change certificate and FY2025-26 issuer annual report record post-change CIN `L24299MH2018PLC422236`. The certified MCA registered-office/ROC jurisdiction transfer history has not been obtained. Do not assert CIN continuity.
- The unlisted transferor's shares and the 2025 merger allotment remain separate from the listed Suven share class; no holder-level allotment or physical-certificate continuity is inferred.
- ACC predecessor-name conflict remains unresolved: primary SEBI material in the repository describes the pre-2006 name differently. Retain both variants until certified ROC history is obtained.
- Infosys Form 20-F 2022 was directly checked and confirms the chronology from Infosys Consultants Private Limited (incorporated 1981-07-02) to Infosys Technologies Private Limited (April 1992), Infosys Technologies Limited (June 1992), and Infosys Limited (June 2011).
- Birla Corporation issuer/ROC chronology and the Radico issuer-published ROC certificate were checked. The SEBI 1999 notice was directly opened; it is a historical notice/lead, not a legal name-change certificate.
- Secondary/mirrored sources for Hi-Tech Winding/Gujarat Winding, Interactive Financial Services/Ideaum, and the Acme U-prefix CIN remain provisional. The MCA-hosted historical-list URL returned an access error in this web-reader check and is not represented as freshly revalidated.
- Corrected the provenance ledger's duplicate `issuer-rta-contact-directory.csv` entry: retained the newer 2026-12-23 audit and removed the older 2026-12-22 structural-only duplicate.
- Added the 19th unique provenance entry for `issuer-alias-evidence-register.csv`; updated its structural audit outcome. The 39 structural rows now reconcile to 19 unique provenance entries and 20 configured files without an individual provenance entry. The 39-file denominator includes metadata/queue files and must not be described as 39 fully verified public issuer registers.

## Source references checked

- SEBI 1999 vanishing-companies notice: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- Infosys Form 20-F 2022, history section: https://www.infosys.com/investors/reports-filings/annual-report/form20f/documents/form20f-2022.pdf#page=37
- Birla Corporation issuer history: https://birlacorporation.com/investors/talavadi-amalgamation/court-convened-meeting.pdf#page=7
- Radico Khaitan issuer-published ROC certificate: https://www.radicokhaitan.com/wp-content/uploads/2025/01/Memorandum-Articles-of-Association.pdf#page=4
- Cohance issuer name-change disclosure and attached MCA certificate: https://www.cohance.com/wp-content/uploads/2025/06/SuvenPharma_SE_intimation_name_change.pdf
- Cohance/NSE FY2025-26 annual report: https://nsearchives.nseindia.com/annual_reports/AR_30685_COHANCE_2025_2026_A_19070825_26082026195427.pdf
- ACC 2022 SEBI Letter of Offer: https://www.sebi.gov.in/sebi_data/commondocs/aug-2022/ACC%20Limited_Letter%20of%20Offer_p.pdf#page=27

## Files changed

1. `data/forgotten-shareholders/issuer-alias-evidence-register.csv` — refined ALIAS-0006 to separate the surviving listed issuer, transferor, listed ISIN continuity and unresolved CIN transition.
2. `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — removed one duplicate older RTA-directory entry; added individual audit for the 14-row alias evidence register.
3. `data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-22.csv` — marked the alias evidence register individually audited with source limitations.
4. This handoff.

## Tests and deployment

- No application code or guided-UI test code changed in this batch.
- This handoff commit will trigger exact-SHA site checks and Finder live acceptance. Results must be checked against the resulting handoff SHA; no parent result is inherited.
- Full 14-scenario guided-UI verification and privacy/accessibility review are not claimed complete by this source-audit batch.

## Remaining release blockers

- 20 configured files still have no individual provenance entry; some are research queues or metadata, not public issuer registers. Continue one file at a time and preserve access/source limitations.
- ACC certified ROC history and old security/depository lineage remain unresolved.
- Suven/Cohance certified MCA registered-office/ROC transfer history and transferor security treatment remain unresolved; listed equity ISIN continuity is supported, not a blanket physical-certificate or holder-continuity conclusion.
- Independent reviewer issue #128 remains a hard gate. No independent reviewer report or signed findings have been received. The project author must not fill in reviewer identity or sign-off.
- Full synthetic guided-UI matrix, privacy, accessibility, security and exact final-SHA desktop/mobile live acceptance remain open.
- Product boundary remains public issuer-evidence discovery plus official personal-verification guidance. Private clues stay local; company matches are leads, not proof of ownership or entitlement.

## Next action

Continue the remaining 20 individual provenance audits, prioritising identity/security history and delisting evidence that can be verified from primary issuer/exchange/regulator sources. Do not declare acceptance or claim nationwide personal-investor discovery.


## Post-handoff integrity correction

After the first handoff commit, a CSV quoting issue in the structural-audit row was detected during the 39-file reconciliation. The structural ledger was restored from the pre-edit main snapshot and the alias audit row was re-applied with valid CSV quoting. The repaired file parses as 39 data rows with 9 columns. The provenance ledger parses as 19 unique entries with no duplicate register names; exactly 20 structural files remain without an individual provenance entry. The correction is committed at `5f139737a9f392456b4363aa2f123adb231437e8`. This is a data-ledger integrity correction only; no application or test code changed.
