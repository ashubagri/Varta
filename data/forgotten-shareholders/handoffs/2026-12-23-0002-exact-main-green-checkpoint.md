# Individual Wealth Finder — exact-main workflow checkpoint

Date: 2026-12-23 00:02 IST
Repository: https://github.com/ashubagri/Varta
Main SHA verified before this handoff: `38a059d578ee07c7b71abfc609ac683dc14169e6`

## Exact-SHA workflow evidence

Push-triggered workflows for the exact main SHA above:
- VARTA site checks, run 51125752865: success. Job `Validate HTML, links and mobile rendering` passed Python maintenance compilation, HTML/local links, XML sitemap, mobile/tablet, and Finder privacy/failure-state browser checks.
- Individual Wealth Finder live acceptance, run 51125752923: success. Checked out the exact pushed commit, waited successfully for that commit's Pages deployment, and passed the published Finder journey.
- GitLab mirror, run 51125752868: success.

No separate Pages-deploy workflow appeared in the exact-SHA push run list. The live acceptance workflow's exact-deployment wait passed; this is not represented as a separate deployment workflow result.

## Current source-audit facts rechecked from main

- The register structural audit lists 39 configured Finder CSV registers. Its row counts are structural/mixed-grain counts, not unique issuers or investors.
- The individual source-provenance audit CSV currently has 11 data rows, leaving 28 configured registers without individual provenance-audit rows.
- The source-provenance CSV preserves source vintage, retrieval date, row grain, URL/publisher and explicit limitations where checked. It does not support claiming all 39 are individually provenance-audited.
- The current structural audit has row counts and duplicate counts but marks unique issuer counts NOT_DERIVED. Do not infer unique-issuer totals from row counts.
- The existing final-acceptance report is historical and contains older tested SHA details; it must not be treated as acceptance for the current main.

## Scope and open gates

The product remains public issuer-level evidence discovery plus official personal-verification guidance. Private clues stay local; company matches are leads, not proof of ownership or entitlement.

Still open:
1. Add individual provenance/freshness/access/coverage/test-outcome audits for the remaining 28 registers.
2. Resolve or explicitly quarantine primary-source issuer/CIN/ROC and security-lineage conflicts, including Suven/Cohance and ACC.
3. Re-run and retain evidence for the complete 14 guided-UI synthetic scenarios and privacy/false-positive/security/accessibility review.
4. Obtain independent human review of the deployed exact SHA and signed findings. Internal CI is not independent sign-off.
5. Only publish final acceptance after all gates and explicit user acceptance are satisfied.

## Files changed in this batch

- This handoff only. No product code or register evidence was changed in this run.

## Next action

Continue individual source-provenance audits from the 39-register structural inventory, selecting a register only when its underlying data and primary source can be lawfully rechecked. Keep unsupported counts and inaccessible evidence explicitly unresolved.
