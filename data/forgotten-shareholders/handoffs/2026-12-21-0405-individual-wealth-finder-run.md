# Individual Wealth Finder — run handoff (21 December 2026, 04:05 IST)

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** `main`  
**Main SHA inspected immediately before this write:** `29cd480e0033cb19a5be161cc59fc8de2c5212f1`  
**Priority:** Individual Wealth Finder only. No Finder source code or datasets were edited in this run; this file records current repository and test state.

## Repository state

- Latest main commit: `29cd480e0033cb19a5be161cc59fc8de2c5212f1`, “Refresh MCA OGD candidates and sync status”.
- This commit was created by the existing scheduled MCA OGD workflow and changed only `data/forgotten-shareholders/ogd-sync-status.json` (2 additions, 2 deletions). It is unrelated to Finder implementation and demonstrates that the existing national-import workflow is still active.
- Open PRs inspected: #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77 and #76. None was modified or merged.
- The MCA OGD workflow run #50688965077 completed successfully against parent SHA `f17ac04bd13087bac85cb76ac3c8ee9fb6859620`; it is not a Finder test.
- The OGD follow-on workflow run #50689005618 was still in progress at inspection. Do not treat it as Finder acceptance.

## Current exact-main workflow evidence

For main SHA `29cd480e0033cb19a5be161cc59fc8de2c5212f1`:
- GitHub Pages build/deployment run #50689004828: completed, success.
- Push on main / CodeQL run #50689007398: completed, success.
- The current run list did not show a Finder live-acceptance or full site-check run attached to this SHA.
- The most recent explicit Finder live acceptance and site checks are on parent SHA `f17ac04bd13087bac85cb76ac3c8ee9fb6859620`: run #50683180820 and #50683180733, both completed successfully. The Pages run on that SHA (#50683179226) also passed.
- Live browser URLs: https://ashubagri.github.io/Varta/forgotten-shareholders.html and https://ashubagri.github.io/Varta/individual-wealth-finder.html. The web fetcher could not retrieve these URLs during this run; do not claim a new live browser verification for `29cd480`.

## Implementation boundary and remaining work

The Finder is a static browser-only public issuer-evidence discovery and official-search routing tool. It has 39 configured public issuer/source CSV registers. Its 39/39 healthy-source test is not a nationwide issuer or investor denominator. Personal clues are local notes in the current tab; only the company clue is used to search issuer-name/alias fields. Personal investor records are not searched by VARTA.

The privacy model at `data/forgotten-shareholders/research/individual-wealth-finder-privacy-model.md` documents this boundary, threat model, data minimisation and requirements before any server-side personal-data feature. The MCA data framework and service documentation confirm that IEPF-4 and IEPF-5 investor-wise records are restricted; do not scrape, mirror or publish them.

Remaining acceptance blockers:
1. Add explicit synthetic fixtures/assertions for all required scenarios: exact/variant names; father/husband distinction; old address; joint holders; duplicate/common names; old company name and merger; physical folio; IEPF transfer; issuer-held unpaid dividend; demat hand-off; missing/restricted data; false-positive candidate; deceased/legal-heir route.
2. Verify each configured public register's actual row count, source vintage, retrieval date and freshness; do not imply a national denominator.
3. Verify issuer successor/security/corporate-action links with primary evidence and preserve conflicts.
4. Run full Finder/site checks, Pages deployment and live mobile/desktop acceptance against one exact latest-main SHA.
5. Publish a current-SHA completion report and obtain user acceptance only after every criterion is evidenced.

No email, registrar contact, form submission or representation was made. No unrelated PR was changed.

## Next action

Continue only on Finder-owned synthetic fixtures and provenance/coverage tests. Before edits, fetch latest main and reconcile concurrent changes. Re-run acceptance against the exact resulting main SHA. Keep unrelated VARTA work paused; the existing MCA OGD scheduled workflow is still active and is not part of Finder acceptance.
