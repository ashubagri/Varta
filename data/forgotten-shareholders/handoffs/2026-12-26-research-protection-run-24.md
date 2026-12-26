# VARTA Research Protection — Run 24 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main commit:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Main tree:** `1f75698cf0a629d1f157a349e695d537f001a12e`; 499 entries / 480 blobs; `truncated=false`.  
**PR #158:** open, Draft, unmerged; base `main` at exact current main SHA; branch `research-protection-controlled-individual-2026-12-25`.  
**PR head before this handoff:** `a07d4f2bfcf946268b3da1fad264f95b2b98e88d`; compare 99 ahead / 0 behind; merge base equals main. GitHub returned `mergeable=false` after the latest docs update. No rebase, force-push or merge attempted.  
**PR tree before this handoff:** `653c2cafab8dc6b0cad99644950a9dc2e3a0444b`; 520 entries / 501 blobs; `truncated=false`.  
**Open PRs:** 41 total including #158; 40 other open PRs.

## Exact-head workflow evidence
- Starting PR head `b1756f355886ddcd67185ea32533302c0522003b`: VARTA site checks run `51899393812`, completed successfully.
- New docs head `a07d4f2bfcf946268b3da1fad264f95b2b98e88d`: no pull_request workflow run returned at final lookup. Do not claim exact-head CI passed.
- No application tests were run in this documentation-only batch.

## Run 24 work completed
1. Re-fetched repository metadata, PR #158, all open PRs, current main commit/tree, PR tree, exact-head workflow runs, audit, policy, inventory, dependency graph and latest handoff.
2. Corrected the live-state discrepancy: the actual PR head at run start was `b1756f355886ddcd67185ea32533302c0522003b`, not the parent SHA `ad2395a80abbc712cd8785c3a7bad3b6c3b5c8f9` stated as the PR head in the Run 23 handoff header. The latter is the parent of the live PR head. Starting-head CI `51899393812` passed.
3. Re-inspected four key current-main consumers:
   - `individual-wealth-finder.html`: 39 configured registers, full `fetch()` + `response.text()`, loaded through `Promise.all`.
   - `recovery-pathway.html`: seven full CSV responses in parallel, including the SEBI cohort, identity evidence, company events, RTA contacts, dividends, IEPF evidence and issuer verification.
   - `forgotten-shareholders.html`: seven issuer/evidence CSV responses in parallel for public issuer panels.
   - `old-shares-problem-solver.html`: eight full CSV responses in parallel through `issuerData()`.
   These client-side filters do not provide selective server-side disclosure.
4. Targeted code search for `issuer-verification-register.csv`, `issuer-year-coverage.csv` and `sebi-vanishing-notice-1999.csv` confirmed additional consumers, including recovery pathway, forgotten-shareholders issuer panels, research data dictionary, and Finder tests. Search results are not yet a complete dependency enumeration.
5. Inspected 14 claimant/case-adjacent files from current main, including commercial prospect materials, claimant workflow, case foundation handoff, RTA contact registers and private-research architecture. The five-file case-intelligence subtree remains schema/template-only in the bounded review; no populated claimant dossier was confirmed in this pass.
6. **R1 public exposure identified:** `data/forgotten-shareholders/commercial/first-25-prospect-research-list.md`, main blob `432f53a2ef189436c1717d4f585f926ce608e8f3`, 9,841 bytes. Full file contains 25 prospect entries, outreach rationale/priority sequencing and eight contact-email fields. The table context identifies organisations rather than named natural-person recipients; domains include free/public-mail providers, so identity/consent basis remains unresolved. No phone, PAN-like, Aadhaar-like, bank-account or credential-token pattern was detected in this file. This is classified R1 unpublished commercial prospect research, not confirmed S1. No email values are reproduced. No application consumer was found by targeted code search; the Markdown file is directly accessible from public Git/raw URLs.
7. Added this file to `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`. New blob `82c25719126ade59f9d83af649788936ea637dcd`; inventory now has 61 data rows (header excluded).
8. Added a bounded finding and live SHA correction to `docs/RESEARCH-EXPOSURE-AUDIT.md`. New blob `d1162be22c317ce6f4cc9c13915ca990af337633`.
9. No actual S1/C1 exposure was confirmed in this bounded scan. Historical Run 03 S1 alert remains unresolved; do not mark it cleared.

## Files changed
- `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv` — added one R1 commercial prospect file row.
- `docs/RESEARCH-EXPOSURE-AUDIT.md` — added Run 11 bounded inspection and live-head correction.
- `data/forgotten-shareholders/handoffs/2026-12-26-research-protection-run-24.md` — this handoff.

## Counts and limitations
- Main tracked blobs: 480.
- PR tracked blobs before this handoff: 501.
- Public asset inventory: 61 data rows.
- Dependency graph: 73 data rows; the eight previously missing Old Shares Problem Solver evidence cells were filled in Run 23.
- Inventory and dependency graph remain incomplete; row presence/filled fields do not establish exhaustive path coverage, legal reuse rights, complete consumer mapping, or full semantic privacy clearance.
- Case/privacy scan is bounded to the listed files; Git history, forks, mirrors, caches and Actions artifacts have not been fully reviewed.
- Historical S1 alert path remains unavailable in the accessible audit trail.

## Safety and tests
- No application code or public data register was moved, deleted, hidden, redacted or rewritten.
- No main modification, merge, deployment, robots.txt change, crawler restriction, history rewrite, external service/package/provider/database/WAF/analytics/AI integration, or print/accessibility restriction.
- No test suite run; exact-head workflow for the new documentation commit is pending.
- Public free individual discovery, official source links, provenance, evidence status, print/save and accessibility remain protected.

## Next steps
1. Verify exact-head CI after this handoff commit.
2. Continue file-by-file inventory for all public data/download assets and complete consumer searches, including scripts, tests, workflows and direct links.
3. Review contact-data basis and consent for R1 commercial prospect material; no public contact values in future audit text.
4. Resolve historical Run 03 S1 path privately.
5. Complete repository-wide credential scan and history/fork/cache review.
6. Design and test a synthetic-only selective-response prototype with minimum fields, server-side access controls, rate limits, anti-enumeration, privacy-safe logs and appeal route.
7. Complete independent privacy/security/accessibility review, qualified Indian legal review, and migration/rollback tests before any production migration.
