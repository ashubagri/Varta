# Individual Wealth Finder — issuer-rta-contacts.csv audit

Date: 2026-12-23 (IST)
Repository: https://github.com/ashubagri/Varta
Audited source: `data/forgotten-shareholders/issuer-rta-contacts.csv`
Main snapshot checked: `3fc63b1799de074b7bd172eb4d46bb252af15f98`

## Recount
- 5 data rows; 0 exact duplicate full rows.
- Four distinct issuer-name labels: Vesuvius India Limited (two records), Infosys Limited, BSE Limited and Frontline Financial Services Limited.
- Four populated CIN values; Infosys CIN is blank in this file.
- All five records contain at least one issuer/instructions URL; Frontline's issuer investor URL is blank and its only supplied source is a historical 2018 contact sheet.
- Record grain is RTA contact/appointment observations, not five unique issuers or current mandates.

## Primary evidence and assessment
1. **Vesuvius India Limited — current RTA transition resolved.** NSE-hosted issuer filing dated 13-May-2026 states CB Management Services Private Limited merged into MUFG Intime India Private Limited effective 08-May-2026 and that MUFG acts as RTA thereafter. Official filing: https://nsearchives.nseindia.com/corporate/VESUVIUS_13052026171120_MergerofRTA.pdf (p.1). Issuer registrar-services page currently lists MUFG contact details: https://www.vesuviusindia.in/en/investors/registrar-services/registrarservices.html. A 12-Oct-2026 issuer filing again identifies MUFG as RTA: https://nsearchives.nseindia.com/corporate/VESUVIUS_12102026160358_letterreg74dpregulations.pdf (p.1). The two CSV rows must remain as distinct historical/current observations; current mandate is MUFG from 08-May-2026, not CBMS.
2. **Infosys Limited.** The row links to the issuer's shareholder-services FAQ and physical-transfer guidance. The issuer FAQ is the primary issuer route: https://www.infosys.com/investors/shareholder-services/faqs.html. The row's CIN is blank; do not infer it from a name-only match in this audit. Current RTA/contact is stated in the issuer FAQ, but the register row's retrieval/check date is 10-Dec-2026 and needs periodic recheck.
3. **BSE Limited.** The row links to BSE-hosted shareholder-service and grievance documents: https://www.bseindia.com/downloads1/Investor_Service_and_Grievance_Handling_Mechanism.pdf and https://www.bseindia.com/downloads1/FAQ_of_shareholders.pdf. These are issuer/exchange-hosted primary materials. The recorded 10-Dec-2026 check date is not a guarantee of current contact; recheck before use.
4. **Frontline Financial Services Limited.** The only supplied contact evidence is an issuer-published 2018 contact sheet: https://frontlinefsl.com/wp-content/uploads/2018/12/Contact-Us.pdf. It is historical and does not establish the current RTA or current contact. Keep the row explicitly historical/unverified for present use; do not upgrade it using name similarity or third-party directories.

## Quality and limitations
- 5 rows are contact/mandate observations, not five issuers.
- 0 exact duplicate rows.
- The two Vesuvius records are not duplicates: one records the former CBMS relationship and one records the post-merger MUFG relationship.
- 1 row (Frontline) lacks a current issuer-investor URL and has only 2018 evidence.
- 1 row (Infosys) has no CIN in this register.
- Source dates are heterogeneous: 2018 historical contact sheet, FY2025 annual-report evidence, and 2026 issuer/exchange service pages/filings. The register has no single source-vintage date.
- No current RTA mandate should be inferred from an old annual report or contact sheet. No investor data was accessed, copied or used.

## Outcome
Individual source audit completed with one material conflict resolved: Vesuvius RTA transition effective 08-May-2026. Frontline current RTA remains unverified; Infosys CIN missing in this register; periodic revalidation remains necessary. This is not proof of any investor's holding or entitlement.

## 23-Dec-2026 exact-main workflow recheck
- Re-fetched repository recent commits; latest main commit before this addendum was `924c08b552312aa91031a84a3be5a6672b84c8cf`.
- Re-fetched this audit note and the source CSV from main before editing. The source CSV still contains five rows, four populated CIN values, and the same historical/current evidence limitations.
- Push-triggered workflows for exact SHA `924c08b552312aa91031a84a3be5a6672b84c8cf`: VARTA site checks run 51228846276 **success**; Individual Wealth Finder live acceptance run 51228846207 **success**; GitLab mirror run 51228846327 **success**.
- These results certify only SHA `924c08b5...`; they do not certify a later commit.
- Independent reviewer issue #128 was re-fetched: open, zero comments, no external sign-off.
- The separate 39-file consolidated audit ledgers were not found at the previously assumed paths (GitHub returned 404); do not claim a refreshed 39-file denominator or increment the prior 18/39 figure from this note alone. Locate the current ledger paths before modifying them.
- No code/browser tests were changed in this documentation-only addendum.
