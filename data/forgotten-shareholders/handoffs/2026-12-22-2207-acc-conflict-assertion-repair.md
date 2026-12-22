# Individual Wealth Finder — ACC conflict-assertion CI repair

Date: 2026-12-22 22:07 IST
Repository: https://github.com/ashubagri/Varta
Main SHA after test repair: `1e24ff5192b092a6cf661dc538f10692b6d8c150`

## Work completed
- Re-fetched main, exact-SHA workflows, current register audit CSV and prior handoff.
- Diagnosed exact-main site-check failure at parent SHA `7aefb1fe84604ded465da616dcbbf9e3dbba278e`: 169 unit tests ran; one assertion failed because the ACC review note explicitly labels the SEBI 2022 wording as a "contradictory filing statement", while the test incorrectly required the literal word "conflict".
- Re-fetched main and affected test file before editing. Updated only the ACC assertion to check the precise evidence wording: `contradictory filing statement`.
- New test-repair commit: `1e24ff5192b092a6cf661dc538f10692b6d8c150`.
- Current audit CSV still contains 11 individual register audit entries (plus header), not 39; 28 remain. Mixed row counts are not unique issuer counts. The file itself records row-level limitations and explicitly marks unique legal-issuer counts as not derived where unsupported.

## Files changed in this batch
- `tools/test_forgotten_shareholders_evidence.py`: corrected ACC conflict assertion.
- This handoff file.

## Exact-SHA workflow evidence at parent
For `7aefb1fe84604ded465da616dcbbf9e3dbba278e`:
- Site checks: failed at `Validate HTML, links and mobile rendering` / Python unit tests, 169 tests, one ACC assertion failure.
- Finder live acceptance: success.
- GitLab mirror: success.
- Pages deployment was not present in the exact-SHA push run list returned for this SHA; do not infer a fresh deploy from the previous SHA.

## Next actions
1. Check exact-SHA workflows for `1e24ff5192b092a6cf661dc538f10692b6d8c150`; inspect any failed job logs and repair actual failures only.
2. Complete the remaining 28 register audits with individual source/count/freshness/provenance evidence.
3. Continue Suven/Cohance CIN/ROC proof and ACC certified ROC transfer filings; MCA FAQ establishes procedure, not ACC-specific filing or effective date.
4. Continue remaining issuer/security lineage, 14 guided-UI scenario verification, privacy/security/accessibility evidence.
5. Obtain genuinely independent external human review of the deployed exact SHA and signed findings.

Product boundary remains public issuer-level evidence discovery plus official personal-verification guidance, not exhaustive personal-investor discovery. Private clues remain local; company hits are leads, not proof of ownership or entitlement. No unrelated VARTA work advanced. No final acceptance claimed.
