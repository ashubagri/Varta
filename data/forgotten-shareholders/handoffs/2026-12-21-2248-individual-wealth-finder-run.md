# Individual Wealth Finder — executable scenario test and exact-SHA handoff

**Run checkpoint:** 21 December 2026, 22:48 IST  
**Canonical repository:** https://github.com/ashubagri/Varta  
**Branch:** `main`  
**Code/test commit:** `cab4ef76bc9630f27417dfcefb31e4232c1407ff`  
**Parent:** `58bbaaf80ced4d64b0b8e281421621d11c2d80ac`  
**Priority:** Individual Wealth Finder only. No other VARTA feature, case study, research stream, automation or cosmetic work was advanced.

## Repository inspection

- Fetched the live repository and `main` before editing; verified the head was `58bbaaf80ced4d64b0b8e281421621d11c2d80ac`.
- Inspected the latest commits, all 14 open pull requests and current workflow runs. Unrelated PRs were left untouched.
- Re-fetched `main` and the target test file immediately before the code edit; the branch head had not moved.
- Updated only `tools/test_individual_wealth_finder_browser.py`; committed directly to `main` without force-push.
- The new browser test now drives each of the 14 synthetic fixture scenarios through the actual guided UI. It asserts the family-relation, holding-type and holder-status controls, submits the guided search, distinguishes company-search from no-company official hand-off, checks the public-lead-only wording, and checks that non-company private clues do not enter request URLs or bodies or browser storage.

## Exact-SHA results for `cab4ef76bc9630f27417dfcefb31e4232c1407ff`

- [VARTA site checks — run 50855931483](https://github.com/ashubagri/Varta/actions/runs/50855931483): **completed / success**. Python compilation and unit-test discovery, HTML/local-link and sitemap checks, mobile/tablet shareholder-page checks, and Finder privacy/failure-state browser tests passed.
- [GitHub Pages deployment — run 50855929485](https://github.com/ashubagri/Varta/actions/runs/50855929485): **completed / success**, including the deploy job.
- [Finder live acceptance — run 50855931568](https://github.com/ashubagri/Varta/actions/runs/50855931568): **completed / success**. The workflow checked out this exact SHA, waited for its Pages deployment, and passed the published mobile/desktop Finder journey.
- [Push on main / CodeQL — run 50855931519](https://github.com/ashubagri/Varta/actions/runs/50855931519): **completed / success**; Python, JavaScript/TypeScript and Actions analyses passed.
- [GitLab mirror — run 50855931606](https://github.com/ashubagri/Varta/actions/runs/50855931606): **completed / success**.
- The separate workflow run [50855930831](https://github.com/ashubagri/Varta/actions/runs/50855930831) was still in progress when this handoff was prepared; it is not represented as passed.

## What this closes

The prior browser test accepted the 14 fixture clues as form inputs but did not submit each scenario through the guided search. This commit closes that specific gap. It does not claim that VARTA matches personal identity clues against investor-wise records. Those clues remain local-only; only company names search the fixed public issuer registers. Where there is no company clue, the UI directs the user to official verification routes.

## Remaining full-acceptance blockers

1. **Independent review:** no external independent human reviewer has supplied a signed privacy, false-positive and accessibility review. Internal tests and CodeQL are not a substitute. A reviewer must inspect the deployed release and publish findings/sign-off.
2. **Source provenance:** the 39 configured public registers are present and load in CI, but the detailed 21-Dec audit records 2,837 mixed rows, not unique issuers or investors. It records 2,299 populated configured source-URL fields; 454 rows in registers with a configured URL field have that field blank, and 84 alias-candidate rows have no configured source-URL field. Underlying source vintage and retrieval freshness are not uniformly complete. Do not invent missing sources or claim national coverage.
3. **Historical lineage:** selected relationships have primary-source support, but conflicts remain, including the Suven/Cohance CIN discrepancy, ACC former-name discrepancy, selected old/current ISIN continuity gaps, and exchange status/date conflicts. Preserve these as unresolved/conflicting; do not assert unsupported succession or certificate continuity.
4. **User acceptance:** product-owner acceptance of the deployed, limited-scope product has not been recorded as a separate release sign-off.

## Product boundary

The deployed Finder is a privacy-preserving public issuer-evidence discovery and official personal-verification guide. It does not search private investor-wise IEPF attachments, issuer-held physical folios or private demat accounts. A company-name match is a research lead, not ownership or entitlement. A missing public result is not proof that no holding exists.

Live entry points:
- https://ashubagri.github.io/Varta/forgotten-shareholders.html
- https://ashubagri.github.io/Varta/individual-wealth-finder.html

## Files changed in this run

- `tools/test_individual_wealth_finder_browser.py` — expanded real-browser scenario submission and privacy assertions.
- This handoff file — exact-SHA results and remaining blockers.

No personal/client identifiers were added. No emails were sent, registrars contacted, forms submitted or claims represented.

## Next action

Obtain an external independent reviewer for privacy, false-positive and accessibility sign-off; close only those provenance and historical-security items that can be supported by primary evidence; then repeat exact-main acceptance. Do not resume unrelated VARTA work until every required acceptance gate and user acceptance are evidenced.


## Follow-up in the same completion sprint

- Added `data/forgotten-shareholders/research/independent-reviewer-checklist.md` in commit `9ef1cbc697f9ef28886dd9e3ebbdfb1232552211`. It gives an external reviewer reproducible privacy, false-positive, provenance, accessibility and security checks, required evidence, and a sign-off attestation. It deliberately contains no reviewer identity or fabricated result.
- The hourly VARTA Individual Wealth Finder automation was updated and remains enabled in Asia/Kolkata. It now targets all remaining release gates A–H, requires an external human sign-off, rechecks current main and exact-SHA workflows each run, and is instructed to stop recommending further work only after genuine final acceptance. Immediate run was also requested.
- At main SHA `86d93b4369080ba3e4f70c32c32c668f02b80e7d`, exact-SHA site checks, Pages deployment, Finder live acceptance, CodeQL and GitLab mirror all completed successfully. The later reviewer-checklist commit has triggered a fresh workflow cycle; its exact-SHA results must be rechecked before release acceptance.
