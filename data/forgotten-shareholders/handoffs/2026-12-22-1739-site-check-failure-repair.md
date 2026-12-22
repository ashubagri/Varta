# Individual Wealth Finder — exact-SHA site-check failure repair

Date: 2026-12-22 17:39 IST
Repository: https://github.com/ashubagri/Varta
Parent main SHA: `c0e0d17f2d905c244e3050f2661744ee6a45743e`

## Failure diagnosed
- Exact-SHA VARTA site-check run for `7f8d6187191e12ed36fbf2226704262f42429708`: run 51047439090, job 157610682712.
- Failure occurred in `python -m unittest discover -s tools -p 'test_*.py'`; 169 tests ran and one failed.
- Stale assertion in `tools/test_forgotten_shareholders_evidence.py` expected the Suven/Cohance review note to say "Do not assume old ISIN continuity".
- Primary evidence in the same review note now supports listed-equity ISIN continuity while explicitly quarantining the CIN/ROC-jurisdiction discrepancy. The old test expectation contradicted the updated evidence and failed to test the actual remaining risk.

## Implementation change
- Updated only `tools/test_forgotten_shareholders_evidence.py`.
- Replaced the obsolete assertion with checks for supported listed-equity ISIN continuity, the unresolved CIN/ROC-jurisdiction transition, the requirement for certified transfer history before asserting CIN continuity, and both recorded CIN values.
- Implementation commit: `c0e0d17f2d905c244e3050f2661744ee6a45743e`.

## Verification
- The failing workflow was diagnosed from the exact GitHub Actions job log, not inferred from the summary.
- No test rerun has yet completed after the fix; fresh exact-SHA site checks, Pages deployment and Finder live acceptance are required.
- At the failed SHA, Finder live acceptance passed and GitLab mirror passed; site checks failed on the single stale assertion.

## Blockers and next actions
1. Verify this test fix on latest main with exact-SHA site checks.
2. If site checks pass, verify the matching Pages deployment and published Finder live acceptance.
3. Continue the remaining 28 individual register audits and primary-source lineage gaps.
4. Keep the independent human review gate open until a genuinely independent reviewer publishes signed findings against the deployed exact SHA.
5. Do not treat this regression repair as final product acceptance.

Product boundary remains public issuer-level evidence discovery plus official verification guidance, not exhaustive personal-investor discovery. No real investor clues or restricted personal data were used. No unrelated VARTA work was advanced.
