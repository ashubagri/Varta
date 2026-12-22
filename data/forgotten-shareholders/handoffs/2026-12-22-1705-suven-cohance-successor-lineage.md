# Individual Wealth Finder — Suven/Cohance lineage and successor-register audit

Date: 2026-12-22 17:05 IST
Repository: https://github.com/ashubagri/Varta
Parent main before batch: `d3fdce90d667f98661cb517ae2c452f0c36549a2`
Lineage implementation commit: `c27f8b2f0a4f2a14447ceb08656b7355d574952f`
Register-audit commit: `a96ca8ec3b1b413b2e87ec7354d9f05ba964e323`
Current main at handoff creation: `a96ca8ec3b1b413b2e87ec7354d9f05ba964e323`

## Files changed
- `data/forgotten-shareholders/company-name-successor-events.csv`: refreshed NAME-0003 with the SEBI 2023 Letter of Offer, the MCA digitally signed certificate attached to the issuer's 7-May-2025 Regulation 30 disclosure, NSE circular NSE/CML/67967 and the Cohance FY2025-26 annual report.
- `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv`: added an individual audit row for `company-name-successor-events.csv`.

## Evidence findings
- The SEBI 2023 Letter of Offer identifies listed Suven Pharmaceuticals Limited with CIN `L24299TG2018PLC128171`, BSE scrip 543064, NSE symbol SUVENPHAR and equity ISIN `INE03QK01018`.
- The MCA digitally signed certificate dated 7-May-2025 certifies the name change from Suven Pharmaceuticals Limited to Cohance Lifesciences Limited and states CIN `L24299MH2018PLC422236`; it says the company was originally incorporated with the Suven Pharmaceuticals name.
- The issuer's 7-May-2025 disclosure states the unlisted erstwhile Cohance Lifesciences Limited (transferor) merged into listed Suven Pharmaceuticals Limited (transferee) under NCLT order dated 27-Mar-2025, effective 1-May-2025.
- NSE circular dated 13-May-2025 makes the listed entity name/symbol change effective 19-May-2025: Suven Pharmaceuticals Limited/SUVENPHAR to Cohance Lifesciences Limited/COHANCE.
- Cohance FY2025-26 annual report records 12,80,02,184 shares allotted on 9-May-2025 to shareholders of the transferor, subsequently admitted for listing and trading.
- Listed equity ISIN continuity is supported. The CIN change remains explicitly quarantined: the name-change certificate does not explain the old/new CIN or ROC-jurisdiction transition. Obtain certified MCA registered-office/ROC transfer history before asserting CIN continuity.
- Keep the unlisted transferor's pre-merger securities distinct from listed Suven/Cohance equity and the 9-May-2025 merger allotment. No physical-certificate conversion, individual allotment, demat balance, ownership or entitlement is inferred.
- ACC predecessor-name conflict remains unresolved between primary SEBI filings. No unsupported selection was made.

## Register audit
- 12 event rows.
- 12 distinct old-name labels and 12 distinct new-name labels; these are event labels, not legal-entity counts.
- 19 URL occurrences and 18 distinct URL targets.
- Legal-entity unique issuer count is not derived.
- Row count is event grain, not issuer/investor count. Register-level publisher/retrieval fields are not normalized per event.
- The audit entry records source classes, dates, coverage limitations and the remaining CIN/ACC conflicts.

## Tests and deployments
- This batch changed evidence data and audit documentation only. No synthetic guided-UI or browser test is claimed for this batch.
- Exact main SHA `d3fdce90d667f98661cb517ae2c452f0c36549a2` was re-fetched before edits. Its exact-SHA workflows passed: VARTA site checks, Pages build/deployment, Finder live acceptance and GitLab mirror.
- The new lineage and audit commits, and this handoff commit, require fresh exact-SHA workflows. Do not transfer the prior SHA's results.

## Blockers and next actions
1. Obtain certified MCA registered-office/ROC transfer history to resolve Suven/Cohance old/new CIN continuity.
2. Resolve ACC predecessor legal-name conflict using certified ROC incorporation/name-change records; preserve conflict until then.
3. Continue the individual audit of all configured public registers, with source publisher, vintage, retrieval date, row counts, missingness, duplicates, uniqueness and access/test outcomes.
4. Continue historical ISIN and exchange-status/date reconciliation using primary sources only.
5. Re-run the full 14-scenario guided-UI matrix and privacy/accessibility/security checks; do not treat this data-only batch as product acceptance.
6. Independent human review remains a hard external gate: a genuinely independent reviewer must inspect the deployed exact SHA and publish signed written findings using `data/forgotten-shareholders/research/independent-reviewer-checklist.md`.
7. Verify exact latest-main site checks, Pages deployment and published live desktop/mobile acceptance after this handoff commit.

No unrelated VARTA feature, case study, SEO, cosmetic work or out-of-scope PR was advanced. Product boundary remains public issuer-level evidence discovery plus official verification guidance, not exhaustive personal-investor search.
