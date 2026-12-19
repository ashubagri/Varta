# VARTA Case Intelligence — dated execution handoff

**Date:** 19 December 2026  
**Repository:** https://github.com/ashubagri/Varta  
**Canonical branch:** `main`  
**Verified main SHA at handoff creation:** `04cc58b2a83a12ae6edc3c20c37e121d0c406a08`  
**Exact Case Intelligence merge commit:** `04cc58b2a83a12ae6edc3c20c37e121d0c406a08`  
**Merged PR:** https://github.com/ashubagri/Varta/pull/99

## Completed
The private-by-design Case Intelligence foundation is merged. It contains:
- `data/forgotten-shareholders/case-intelligence/README.md`
- `data/forgotten-shareholders/case-intelligence/case-record.schema.json`
- `data/forgotten-shareholders/case-intelligence/evidence-ledger-template.csv`
- `tools/case_intelligence.py`
- `tools/test_case_intelligence.py`
- `tools/test_case_intelligence_workflows.py`

The model and validators cover evidence status and provenance, public/private boundaries, issuer attribution, holding reconstruction, entitlement versus allotment, dividend/IEPF transfer evidence, registrar objections, authority routing, cross-references and human approval before external action. Synthetic scenarios cover an RTA objection with missing dividend acknowledgement and an amount with no issuer identifier. No client personal data is present.

## Verified test evidence
Latest PR-head GitHub Actions run **50465158262** succeeded on `48d1e4b93746ceb8c62b65d427f31f87b340dd33`:
- 117 Python unit tests passed.
- 173 HTML files parsed; all local href/src targets and sitemap URLs exist.
- 162 unique VARTA sitemap URLs validated.
- 87 responsive page/viewport checks across 29 pages and 3 widths.
- Functional smoke checks for nine recovery journeys completed.

## Outstanding verification
At the last check after merge:
- Main push site-check run **50466420618** was queued.
- GitLab mirror run **50466420646** was in progress.
- CodeQL run **50466420777** was queued.
- Live GitHub Pages URL checks were not verified; web page opens returned retrieval errors.
- PR #98 remained open and needs separate review.
- MCA OGD status is still the previously recorded 70-name checkpoint/no-op, not a fresh national import.

## In-flight and privacy
There are no unmerged files from PR #99. All public artifacts use generic descriptions and synthetic data. Actual client case files, names, folios, certificates, distinctive numbers, addresses, signatures, bank details, private correspondence and investor-wise IEPF rows must remain in separately secured private storage and must never enter Git history.

The ₹17,019 Case B amount remains **unidentified** pending its original company-wise filing or another primary issuer identifier. Keep it separate from all other amounts. No fuzzy name/address match is allowed.

## Next action
1. Fetch current `main` again and inspect the post-merge site-check, GitLab mirror and CodeQL runs.
2. Verify live Pages deployment independently.
3. Review PR #98 and its evidence/CI.
4. Continue the private storage, encryption, access-control, OCR/human-review, audit, retention/deletion and dossier architecture before any live client intake.
5. Keep issuer identity, IEPF, successor-security and authority links primary-source-backed.

**Resume from:** the first unfinished item above. Always refresh `main` before editing; never force-push or overwrite concurrent changes.
