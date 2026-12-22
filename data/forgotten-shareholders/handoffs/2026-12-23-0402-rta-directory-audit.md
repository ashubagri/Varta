# Individual Wealth Finder — RTA directory audit handoff

Date: 2026-12-23 04:02 IST
Repository: https://github.com/ashubagri/Varta
Main SHA before handoff: `6f20c496c2a68506863f521f53b7d7b39e426521`

## Material changes
- Audited `rta-directory.csv`: 4 provider rows, 0 exact duplicate full rows.
- Checked SEBI's live recognised RTA intermediary directory and CDSL's official RTA list (CDSL page says updated 2026-11-17).
- Classified this file accurately as a provider seed directory, not a complete RTA universe and not four issuer mandates.
- One row maps Bigshare to Charms Industries Limited; the other three are unmapped provider seeds. Current registration-directory presence does not prove an issuer-specific mandate or appointment effective date.
- Unique issuer count remains NOT_DERIVED.

## Files changed
1. `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv`
2. `data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-22.csv`
3. This handoff.

## Verification
- SEBI recognised intermediary directory: https://www.sebi.gov.in/sebiweb/other/OtherAction.do?doRecognisedFpi=yes&intmId=10
- CDSL RTA list: https://www.cdslindia.com/RTA/rta-list.aspx (page reports update 2026-11-17).
- SEBI's January 2026 RTA FAQ confirms RTAs servicing listed companies must be SEBI-registered and directs users to SEBI, BSE, NSE and issuer sites for RTA details.
- Exact-main push workflows on parent `4d0086a2fc40c73d02b3e9f583f536d60873ba92`: site checks, Finder live acceptance and GitLab mirror all passed. New commits require their own exact-SHA checks.
- No claim that issuer-specific mandate dates or full national RTA coverage have been established.

## Remaining blockers and next action
- 24 configured files still lack individual provenance audit rows.
- BSE 2017/2023 primary notice retrieval, ACC and Suven/Cohance ROC/CIN reconciliation, and selected historical ISIN/exchange-status conflicts remain open.
- Reverify full 14-scenario UI suite and privacy/security/accessibility evidence.
- Issue #128 remains open with zero comments; an independent human must inspect the deployed exact SHA and publish written findings/sign-off.
- Next: audit the next configured register based on actual row grain and source evidence, then check exact-SHA workflows.
- Product boundary: public issuer-level evidence discovery plus official verification guidance, not exhaustive nationwide personal-investor discovery.
