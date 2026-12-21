# Individual Wealth Finder — 22 Dec 2026 primary-source and CI handoff

**Current main SHA before this handoff:** `f3b2756be475d35217adf02f12e6cc3b734acbdc`  
**Repository:** https://github.com/ashubagri/Varta  
**Priority:** Individual Wealth Finder only.

## Material work in this batch

Added `data/forgotten-shareholders/research/mca-isin-primary-source-observation-2026-12-22.md`.

It records current official MCA company-name search, MCA change-of-name procedure, MCA Find CIN service and the SEBI ISIN_I directory row for IB Infotech Enterprises / formerly Indian Beverages. Each observation includes publisher, URL, retrieval date, available date limitations, evidence class and careful scope. It explicitly does not infer historic ISIN or certificate continuity and leaves Suven/Cohance, ACC, Infosys and exchange status/date conflicts unresolved.

## Exact-SHA workflow results for prior main `961924db126f6ada6af40d00893cb475b923c615`

- [Pages deployment — run 50893555803](https://github.com/ashubagri/Varta/actions/runs/50893555803): success.
- [Finder live acceptance — run 50893557724](https://github.com/ashubagri/Varta/actions/runs/50893557724): success.
- [GitLab mirror — run 50893557707](https://github.com/ashubagri/Varta/actions/runs/50893557707): success.
- [Push/CodeQL — run 50893556116](https://github.com/ashubagri/Varta/actions/runs/50893556116): success.
- [VARTA site checks — run 50893557694](https://github.com/ashubagri/Varta/actions/runs/50893557694): **failure**. The `Compile Python maintenance tools` step failed; all later steps were skipped. The check-run exposed two annotations but the GitHub connector did not permit retrieving the annotation endpoint/log details in this run. Do not assume this is a product test failure or silently mark it resolved. Next action: inspect the failing compile step's exact annotation/log, identify the offending file/line, fix only after re-fetching latest main and affected file, then rerun exact-SHA checks.
- [Dynamic handoff run — 50893557308](https://github.com/ashubagri/Varta/actions/runs/50893557308): success.

## Current release blockers

1. Site-check Python compilation failure above requires diagnosis and repair.
2. Row-level source provenance/freshness for all 39 registers is not yet fully closed.
3. Historical lineage remains partial: Suven/Cohance CIN, ACC former-name, selected old/current ISIN continuity and exchange status/date conflicts remain quarantined.
4. No independent human privacy/false-positive/accessibility review has signed the deployed exact SHA.
5. Explicit product-owner acceptance has not been recorded.

## Product boundary

Public issuer-evidence discovery and official personal-verification guidance only. Private holder/family/address/certificate clues remain local; only company names search public issuer registers. A match is a research lead, not proof of ownership or entitlement. No result is not proof of no holding.

## Next action

Inspect and repair the Python compilation failure first. Then rerun all exact-SHA workflows for the resulting main commit, continue row-level provenance and primary-source lineage reconciliation, and prepare the deployed-SHA independent-review package. Keep the hourly task enabled. No unrelated VARTA work was advanced; no private investor data or claims were submitted.
