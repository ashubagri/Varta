# Individual Wealth Finder — 11:08 IST issuer RTA contacts audit

Repository: https://github.com/ashubagri/Varta
Main SHA before handoff: `be10ebc08bc5c6846258c73144409c60a9c2ef02`

## Work completed
- Individually audited `issuer-rta-contacts.csv` (5 rows) against current public issuer/exchange sources.
- Added the 19th provenance-ledger entry. Five rows represent four issuer-name labels; Vesuvius has separate current and historical observations.
- Updated the matching structural-ledger outcome from OPEN to INDIVIDUAL AUDIT RECORDED.
- Rechecked all five source rows; 0 exact duplicate full rows.
- Vesuvius current issuer registrar page identifies MUFG Intime; the prior FY2025 CB Management entry is historical and must not be used as current.
- Infosys investor-service page identifies KFin Technologies.
- BSE's NSE-hosted 1-Dec-2026 notice confirms KFin Technologies remains its RTA and records the corporate-office address change effective 1-Dec-2026.
- Frontline remains quarantined: its issuer contact page lists Link Intime, while an Oct-2026 exchange filing result identifies MUFG Intime (formerly Link Intime). No appointment-effective date inferred; current primary filing/page refresh is still needed.

## Primary source references
- Vesuvius registrar services: https://www.vesuviusindia.in/en/investors/registrar-services/registrarservices.html
- Infosys investor services: https://www.infosys.com/investors/shareholder-services/investors-service.html
- BSE RTA address notice (NSE archive): https://nsearchives.nseindia.com/corporate/BSE1_01122026152717_NSEIntimation.pdf
- BSE FY2025-26 annual report (NSE archive): https://nsearchives.nseindia.com/annual_reports/AR_29957_BSE_2025_2026_A_15352240_23072026103201.pdf
- Frontline issuer contact page: https://frontlinefsl.com/contactus/
- Frontline Oct-2026 exchange filing surfaced in current public search; direct primary attachment still required to resolve the website conflict.

## Files changed
1. `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — appended issuer-rta-contacts.csv audit row (19 provenance entries).
2. `data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-22.csv` — updated the matching 5-row structural record.
3. This handoff.

## Tests and deployments
- No application or browser test code changed in this batch.
- Parent SHA `348df926e11cee6ad81aa481d9355f0624532cd0` had successful site checks, Pages deployment, Finder live acceptance, CodeQL and GitLab mirror (runs 51247907957, 51247906439, 51247907932, 51247908152, 51247907914 respectively).
- The two audit commits and this handoff each require their own exact-SHA workflow verification; no result is inherited from the parent.

## Audit accounting and blockers
- Structural ledger remains 39 configured file records.
- Provenance ledger now has 19 individual records; 20 configured files still have no individual provenance row. Some records are metadata/queue files, not public issuer registers.
- Provenance rows are not all fully verified registers; evidence gaps and restricted sources remain explicit.
- ACC and Suven/Cohance identity/security lineage issues, selected ISIN continuity gaps, full synthetic/privacy/accessibility evidence and independent review remain open.
- Independent reviewer issue #128 remains open with no comments or sign-off. A human reviewer independent of the project author must inspect the deployed exact SHA and publish written findings.

## Next action
Reconcile the remaining structural-only records one at a time against primary sources; next prioritize a register with accessible issuer/exchange evidence. Continue exact-SHA workflows and do not claim nationwide personal-investor discovery. Product boundary remains public issuer-level evidence discovery plus official personal-verification guidance; private clues stay local and company matches are leads, not proof of ownership or entitlement.
