# VARTA Individual Wealth Finder — ACC CIN regression repair

Date: 2026-12-22 19:07 IST
Repository: ashubagri/Varta
Parent main SHA: `91795feb8466d02badc757e438dea46c31f632ec`

## Exact-SHA failure diagnosed
- Main SHA `6b2339b795c29947dc9cad05304b77ce79306298`.
- Site-check run 51059732928, job 157652630625.
- Python suite: 169 tests, one failure in `test_primary_issuer_successor_and_isin_crosswalks_keep_conflicts_explicit`.
- Stale assertion expected ACC's predecessor Maharashtra CIN in the current `CIN` field. The lineage row now separately records current Gujarat CIN and predecessor Maharashtra CIN after the registered-office/ROC transition.

## Change
- Updated `tools/test_forgotten_shareholders_evidence.py` to assert current CIN `L26940GJ1936PLC149771`, predecessor CIN `L26940MH1936PLC002515`, the registered-office/ROC transition, and the remaining need for certified ROC transfer evidence.
- Implementation commit: `91795feb8466d02badc757e438dea46c31f632ec`.

## Workflow evidence at previous SHA
- Finder live acceptance: passed.
- Pages deployment: passed.
- GitLab mirror: passed.
- VARTA site checks: failed only on the stale ACC CIN assertion above.

## Next actions / blockers
1. Verify exact-SHA site checks, Pages deployment, Finder live acceptance and mirror for the new main SHA.
2. Reconcile remaining lineage gaps and complete 28 outstanding individual register audits.
3. Preserve independent human review as a hard gate; no external signed review is recorded.
4. Final report and user acceptance remain open.
Product boundary remains public issuer-level evidence discovery and official verification guidance, not exhaustive personal-investor search. No private investor clues or restricted personal data were used.
