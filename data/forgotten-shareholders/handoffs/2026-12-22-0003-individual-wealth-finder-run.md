# Individual Wealth Finder — 22 Dec 2026 00:03 IST handoff

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Main SHA before this handoff:** `406fa449286f1c9214e2220d527a5bfdee8830ec`  
**Scope:** Individual Wealth Finder only.

## Material work this run

Added `data/forgotten-shareholders/research/official-source-observation-2026-12-22-0003.md` (commit `406fa449286f1c9214e2220d527a5bfdee8830ec`). It records live 22-Dec-2026 observations from the SEBI ISIN directory and MCA company master-data search route, their publishers, retrieval date, exact observations and limits.

The current SEBI alphabet-I directory displays IB Infotech Enterprises Ltd (formerly Indian Beverages Ltd), active equity ISIN INE162901016 and separate Demat ISIN INE678B01013. It also lists separate Infosys Technologies FV Rs.10 and FV Rs.5 ISIN rows alongside other Infosys security records. No lifecycle bridge is inferred; old/current Infosys ISINs remain distinct pending depository lifecycle/corporate-action evidence.

MCA's current company master-data page provides name/CIN/ROC/state search. It is an official verification route, not a bulk historical investor register. MCA help documentation describes master data as based on company-filed eForms.

## Exact-SHA checks

At main SHA `b9756ca45c323264635669b12be3f819b1099433`, exact-SHA workflows completed successfully:
- Pages deployment: run 50858890826 — success.
- VARTA site checks: run 50858891049 — success.
- Finder live acceptance: run 50858891117 — success.
- Push/CodeQL workflow: run 50858890937 — success.
- GitLab mirror: run 50858891243 — success.

The new source-observation commit and this handoff commit require their own fresh exact-SHA workflows. Do not transfer the above results to later SHAs.

## Remaining release blockers

1. 39-register structural audit is complete for the stated snapshot, but row-level source provenance, source vintage/retrieval dates and freshness remain incomplete.
2. Historical issuer/security lineage remains partial: Suven/Cohance CIN discrepancy, ACC former-name discrepancy, Infosys old/current ISIN lifecycle gaps and selected exchange status/date conflicts remain open or quarantined.
3. Independent external human privacy, false-positive and accessibility review remains a hard gate; the checklist is `data/forgotten-shareholders/research/independent-reviewer-checklist.md`. No reviewer sign-off has been fabricated.
4. Separate user/product-owner acceptance remains unrecorded.

## Product boundary

The Finder is public issuer-evidence discovery and official personal-verification guidance, not exhaustive nationwide personal-investor search. Private holder/family/address/certificate clues remain local; only company names search public issuer registers. A match is a lead, not proof of ownership or entitlement.

## Next action

Re-fetch latest main, check exact-SHA workflows for the new commits, continue source-level provenance and primary historical security reconciliation, and prepare the deployed exact-SHA package for an independent human reviewer. Keep the hourly task enabled while any acceptance gate is open.

No personal investor data was accessed or added. No registrar was contacted, no claim/email submitted, and no unrelated VARTA work advanced.
