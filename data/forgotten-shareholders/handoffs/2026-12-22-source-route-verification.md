# Individual Wealth Finder — 22 Dec 2026 source-route verification handoff

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Source-observation commit:** `58fe830cc75fa7c27f176487fc31145b842d8512`  
**Scope:** Individual Wealth Finder only.

## Material work
Updated `data/forgotten-shareholders/research/official-source-observation-2026-12-22-0003.md` with a regulator-published cross-check of the Finder's official verification routes:
- SEBI Investor FAQ, Chapter VIII, January 2026, page 43: https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf#page=43
- Retrieved 22-Dec-2026; publication date distinguished from retrieval date.
- The FAQ directs investors to BSE/NSE corporate-action and company-directory routes for dividends, annual reports, company and RTA details, and MCA Master Data for company details.
- This supports the official guidance architecture only; it does not prove personal shareholding, entitlement or public-register completeness.

## Exact-SHA test status
At prior main SHA `7171d566a8aa2c50c5a9b2e7c45d1dff694fbb86`, all fetched exact-SHA workflows passed:
- Pages deployment run 50870593322 — success.
- Finder live acceptance run 50870596191 — success.
- VARTA site checks run 50870596203 — success.
- Push/CodeQL run 50870595172 — success.
- GitLab mirror run 50870596115 — success.

The source-observation update SHA `58fe830cc75fa7c27f176487fc31145b842d8512` had no workflow runs returned immediately after commit; its exact-SHA CI, Pages deployment and live acceptance must be checked again. Do not transfer results from 7171d56.

## Open release blockers
1. Row-level provenance/freshness for all 39 registers is still incomplete; prior structural audit does not satisfy source-vintage, retrieval, publisher, unique-issuer and coverage requirements for every row/register.
2. Historical lineage remains partial: Suven/Cohance CIN, ACC former-name, Infosys old/current ISIN lifecycle and selected exchange status/date conflicts remain unresolved or quarantined.
3. Independent external human privacy, false-positive and accessibility review remains outstanding. The checklist is `data/forgotten-shareholders/research/independent-reviewer-checklist.md`; no sign-off is claimed.
4. Explicit user/product-owner acceptance is outstanding.

## Product boundary
Public issuer-evidence discovery and official personal-verification guidance only. Private holder/family/address/certificate clues stay local; only company names search public issuer registers. A match is a lead, not proof of ownership or entitlement. Not exhaustive nationwide personal-investor discovery.

## Next action
Re-fetch main and exact-SHA workflows; continue register-level provenance reconciliation and primary-source lineage work. Keep the hourly task enabled while any gate is open. Do not touch unrelated VARTA work.
