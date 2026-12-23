# Individual Wealth Finder — issuer RTA contacts audit handoff

Date: 2026-12-23 08:00 IST
Repository: https://github.com/ashubagri/Varta
Main SHA before this handoff: `ea53221dd2f0efea9d30e907403740a729d4678f`

## Material work
- Re-fetched main and the affected register files before audit.
- Audited `data/forgotten-shareholders/issuer-rta-contacts.csv`: 5 rows, 0 exact duplicate full rows, four distinct issuer-name labels; these are contact/mandate observations, not five unique issuers.
- Resolved Vesuvius India RTA conflict from the issuer's NSE-hosted 13-May-2026 filing: CB Management Services merged into MUFG Intime effective 08-May-2026. Current issuer registrar page and 12-Oct-2026 NSE filing corroborate MUFG.
- Preserved Frontline's 2018 RTA contact sheet as historical only; current RTA remains unverified. Infosys row has blank CIN; do not infer it from name-only matching.
- Added detailed evidence/limitations note at `data/forgotten-shareholders/research/register-audits/issuer-rta-contacts-2026-12-23.md`.

## Files changed
- `data/forgotten-shareholders/research/register-audits/issuer-rta-contacts-2026-12-23.md`
- This handoff.

## Validation and workflows
- Source CSV recounted from main; no code or browser tests changed in this documentation-only batch.
- Primary issuer/exchange sources checked: Vesuvius NSE filing 13-May-2026 (RTA merger effective 08-May-2026), Vesuvius issuer registrar page, Vesuvius NSE filing 12-Oct-2026, Infosys issuer shareholder FAQ, BSE-hosted investor-service documents and Frontline issuer 2018 contact sheet.
- Push-triggered workflows for the audit commit and this handoff must be checked by exact SHA; no previous green result is carried forward.

## Audit accounting
- This is a detailed supplementary audit note. The 39-file structural audit and consolidated provenance CSV have not yet been updated in this batch; do not increment the consolidated 18/39 count until those ledgers are reconciled on a freshly fetched main SHA.

## Blockers
- Frontline current RTA/contact not established; 2018 sheet is historical only.
- Infosys CIN missing in the audited register.
- ACC and Suven/Cohance lineage issues, remaining register audits, full synthetic/privacy/security/accessibility evidence and independent review remain open.
- Independent reviewer issue #128 has no comments or report. Independent external sign-off remains a hard gate.

## Next action
Re-fetch main and exact-SHA push workflows. Re-fetch both consolidated audit ledgers before adding this register's row and reconcile all 39 configured filenames and denominators. Continue primary-source lineage work without inferring identity from name similarity.

## Product boundary
Public issuer-level evidence discovery plus official personal-verification guidance. Private personal clues remain local. A company match is a lead, not proof of ownership or entitlement. This is not an exhaustive nationwide personal-investor search engine.
