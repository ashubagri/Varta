# Individual Wealth Finder — IEPF public disclosure provenance audit

Date: 2026-12-22 15:04 IST  
Repository: https://github.com/ashubagri/Varta  
Parent main before batch: `03361c0037cfafb4e692a43b773c186932fc68f0`  
Implementation commit: `730b4861cac2feaf9f061556101a40d0163af638`

## Files changed
- `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — added an individual provenance row for `iepf-public-disclosures.csv`.
- This handoff records the exact implementation commit and evidence limits.

## Verified register findings
- 23 data rows; 23/23 have source title and source URL; 23 distinct URLs; zero exact duplicate full rows.
- 17 distinct `issuer_name` labels and 17 VFS IDs. This is a count of labels/IDs, not independently established legal-entity uniqueness.
- Publication dates range 2022-09-02 through 2026-12-17. Dates represent different document types and fiscal periods, not a common vintage.
- Host counts: NSE archive 13; Business Standard document mirror 3; BSE archive 1; issuer-hosted domains 5; IREDA-hosted newspaper PDF 1.
- Evidence types include historical annual-report statements, aggregate completed IEPF transfers, future/pre-transfer notices, due-date schedules and no-dividend statements. These must remain distinct.
- Three Business Standard-hosted PDFs are explicitly treated as third-party mirrors of issuer/exchange filings. The IREDA-hosted Cohance notice is a newspaper-publication reproduction, not an issuer-hosted page.
- Structural register inspection completed on 2026-12-22. This batch did not individually re-fetch/hash all 23 URLs; URL presence must not be represented as live availability verification.
- No holder-level personal data was copied. Aggregate figures and issuer disclosures do not establish any investor's ownership or entitlement.

## Official public-source lookup
- MCA Form IEPF-4 page: https://www.mca.gov.in/bin/ebook/dms/getdocument?actionType=open&doc=MTMzNTI%3D&docCategory=Forms — describes statement of shares transferred and information on unclaimed/unpaid dividend.
- MCA IEPF Services: https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html — service/form listing checked 2026-12-22.
- MCA company-services FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/company-services/others.html — says public company/LLP documents can be viewed under VPD/GCC; form submission requires login. No login/CAPTCHA bypass was attempted.
- MCA IEPFA page: https://www.mca.gov.in/content/mca/global/en/about-us/affiliated-offices/iepfa.html — describes IEPFA's refund role.
- MCA IEPF Rules source: https://www.mca.gov.in/Ministry/pdf/Rules_06092016.pdf#page=23 — Rule 6(8) describes annual IEPF-2 statements and underlying details.

## Tests and workflows
- Source CSV was re-fetched from main immediately before audit; blob SHA `e586699e4d4b5a13bc71507812d794349faba900`.
- Provenance audit file was re-fetched at parent SHA and updated using its current blob SHA.
- Exact parent main `03361c0037cfafb4e692a43b773c186932fc68f0` push workflows all completed successfully: VARTA site checks, Individual Wealth Finder live acceptance and GitLab mirror.
- The new audit commit `730b4861cac2feaf9f061556101a40d0163af638` has not yet been tested. Re-fetch exact-SHA workflows after this handoff commit. No synthetic test, deployment, accessibility review or privacy test is claimed for this data-only batch.

## Open gates and next action
- Gate A remains open: the audit table now has nine detailed entries; remaining configured registers still need individual row-grain, count, source lineage, vintage, freshness, missingness, uniqueness, access and limitations checks.
- Gate B remains open: Suven/Cohance CIN and ISIN lineage, ACC former-name discrepancy, and selected exchange-status/date conflicts need primary evidence or explicit quarantine.
- Gates C/D remain open pending exact-main guided-UI scenario execution and privacy, false-positive, security and accessibility evidence.
- Gate E remains a hard external dependency: an independent human must inspect the deployed exact SHA and publish written signed findings using `data/forgotten-shareholders/research/independent-reviewer-checklist.md`. AI/CI self-review does not satisfy this gate.
- Gate F: verify exact latest-main site checks, Pages deployment and live desktop/mobile Finder acceptance.
- Gate G: final acceptance report and explicit user acceptance remain open.
- Gate H: preserve the public issuer-evidence discovery and official personal-verification guide boundary; never describe this as exhaustive personal-investor search.

Next implementation action: select the next configured register from the current 39-source inventory, re-fetch it at latest main, recalculate row/duplicate/issuer/source counts, and add a source-backed individual audit row. Do not infer source availability from URL presence.
