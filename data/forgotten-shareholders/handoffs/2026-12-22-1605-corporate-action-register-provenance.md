# Individual Wealth Finder — corporate-action register provenance audit

Date: 2026-12-22 16:05 IST
Repository: https://github.com/ashubagri/Varta
Parent main before batch: `f86579f6c152e3e4129bf16dd108681127ae2d45`
Implementation commit: `961b2d3eec7c728261d39156774d0192b3fba1e6`

## Files changed
- `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — added individual audit row for `corporate-action-history.csv`.
- This handoff records the evidence limits and next action.

## Register findings
- 8 event rows; 8/8 have source title and a populated source_url cell; semicolon-splitting produces 13 individual URL targets.
- 7 distinct issuer-name labels; legal-entity uniqueness not independently established; zero exact duplicate full rows.
- Source/event dates vary from historical 2002 identity event through 2026 corporate actions; there is no single register vintage or row-level publisher/retrieval schema.
- Three of eight direct URL checks were readable through the web reader; five returned access errors. Access errors do not prove the URLs are dead. No bypass was attempted.
- Directly readable primary evidence: BSE Limited NSE-hosted bonus record-date filing (12-May-2025) confirms 2:1 bonus, record date 23-May-2025 and deemed allotment 26-May-2025; Interactive Financial Services issuer Letter of Offer (13-Jan-2025) confirms 13 rights shares per 10 held on 17-Jan-2025 at ₹30 per share; Jullundur Motor Agency NSE filing (11-Dec-2026) confirms aggregate extinguishment of 12,59,754 shares and contains depository/RTA annexures.
- The JMA filing includes investor-specific annexure fields. No personal/account identifiers were copied into the audit or handoff.
- Important row-key defect: action_id `CA-0003` is reused for INDIA GLYCOLS LIMITED (proposed split) and RADICO KHAITAN LIMITED (historical reverse-merger identity event). Do not treat action_id as a unique key. Correction requires an explicit source-file change with traceable identifiers; not changed in this batch.
- Proposed split, completed action, legal-identity event and aggregate dividend payment are different evidence classes. No individual ownership, entitlement, allotment, payment or depository credit is inferred.
- Remaining event-level limitations: Vesuvius old-ISIN mapping missing; Charms final exchange/depository execution not independently verified; JMA dividend exact payment date and holder-level residual unpaid status unresolved; IFSL individual rights application/allotment not established.

## Tests and workflows
- Re-fetched `corporate-action-history.csv` at main SHA `f86579f6c152e3e4129bf16dd108681127ae2d45`; blob SHA `88f600f32ee715de4c95d6523512a22f4b7fd16f`.
- Re-fetched audit file immediately before edit; blob SHA `55cd51894d4e4a3a0cd705626577fee0a64607f0`.
- Structural counts recalculated from the current 8 data rows. No synthetic guided-UI test or browser acceptance claimed for this data-only audit.
- Exact main `f86579f6c152e3e4129bf16dd108681127ae2d45` workflows were checked: VARTA site checks passed, Individual Wealth Finder live acceptance passed, GitLab mirror passed. The prior implementation SHA `730b4861cac2feaf9f061556101a40d0163af638` had a live-acceptance failure, but the later handoff/main SHA run succeeded.
- New audit commit `961b2d3eec7c728261d39156774d0192b3fba1e6` and this handoff commit require fresh exact-SHA workflows.

## Other repository state
- Open PR #120 concerns a corporate-action entitlement engine and is outside this run's allowed scope. It was not reviewed, merged, or modified.
- GitHub main remains the only source of truth.

## Open gates and next action
- Gate A remains open: ten individual register audit entries now exist; remaining configured registers need row-grain/count/source/vintage/freshness/missingness/uniqueness/access/test audits.
- Gate B remains open: Suven/Cohance CIN and ISIN lineage, ACC former-name conflict and selected exchange-status/date conflicts require primary evidence or visible quarantine.
- Gates C/D remain open pending full guided UI scenario execution plus privacy, false-positive, security and accessibility evidence.
- Gate E remains a hard external dependency: a genuinely independent human reviewer must inspect the deployed exact SHA and publish signed written findings using `data/forgotten-shareholders/research/independent-reviewer-checklist.md`. AI and CI cannot satisfy this.
- Gate F: verify exact latest-main CI, Pages deployment and published live desktop/mobile Finder acceptance.
- Gate G: final evidence-based report and explicit user acceptance remain open.
- Gate H: maintain the issuer-level public-evidence discovery and official personal-verification guide boundary; do not describe it as exhaustive personal-investor search.

Next implementation action: audit `company-name-successor-events.csv` row by row, starting with the Suven/Cohance and ACC conflicts; re-fetch file and main before every edit, and preserve unresolved conflicts rather than infer continuity.
