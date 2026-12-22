# Individual Wealth Finder — 39-register structural audit snapshot

Date: 2026-12-22 11:05 IST
Repository: ashubagri/Varta
Base main SHA: 994cec9d05614df1363dc7ba4ff937a13759bfdc
Structural audit commit: 5d1da9f315f84f4c1656048a8c33ef856d5ef6bc

## Files changed
- Added data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-22.csv.
- No application behavior, source register, personal-data handling, or unrelated VARTA feature changed.

## Reverified structural evidence
- Re-fetched all 39 CSV files referenced by individual-wealth-finder.html from the exact base main SHA.
- Recounted CSV data rows from file contents and compared them with the current test baseline.
- Total: 2,840 mixed-purpose data rows across 39 configured CSVs.
- Exact duplicate full rows: 0 in each of the 39 files.
- These are mixed evidence/candidate/event/metadata rows, not unique issuers, investors, shareholders or entitlements.
- Unique issuer counts are deliberately marked NOT_DERIVED because row grain differs and no generic name count would be reliable.
- The new inventory records per-file row counts and limitations. It explicitly marks source-level publisher, vintage, retrieval/freshness and full provenance audit as OPEN; it is not a claim that gate A is complete.

## Exact-SHA workflow evidence for base main
For 994cec9d05614df1363dc7ba4ff937a13759bfdc, GitHub push workflows:
- Site checks run 50973529654: success.
- Individual Wealth Finder live acceptance run 50973529758: success.
- GitLab mirror run 50973529634: success.
The live acceptance workflow passed on this exact SHA. The new structural-audit commit and this handoff still require their own fresh exact-SHA workflows.

## Open blockers
1. Gate A remains open: individual source URL/publisher, source-vintage and retrieval date, row grain, unique issuer derivation where valid, missing fields, coverage limits and test outcomes must be audited register by register. This snapshot establishes only structural counts and exact duplicate checks.
2. Gate B remains open: resolve or visibly quarantine Suven/Cohance, ACC, selected ISIN and exchange-status conflicts from primary evidence.
3. Gate C/D require continued exact synthetic guided-UI, privacy, security, false-positive and accessibility evidence on final SHA.
4. Gate E requires a genuinely independent human reviewer to inspect the deployed exact SHA and publish written findings/sign-off. Internal tests are not independent review.
5. Gate F requires exact latest-main site checks, Pages deployment and published desktop/mobile live acceptance.
6. Gate G requires a final report against the exact tested SHA and explicit user acceptance.

## Next action
Use this 39-file inventory as the denominator for source-by-source provenance review. Start with records whose row-level source/publisher/vintage fields are absent or stale. Do not infer unique issuer counts from mixed rows, and do not claim nationwide personal-investor coverage.
