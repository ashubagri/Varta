# Independent review handoff — Individual Wealth Finder

Prepared: 27-Dec-2026  
Repository: https://github.com/ashubagri/Varta  
Main baseline: `bd012745047c529006a6ddcc92ec378c5cb03a49`  
Evidence PR: https://github.com/ashubagri/Varta/pull/169  
PR test head: `e33452575744e88c27c2de5c81cb5f9d6330e5e0`  
Status: **Handoff prepared. No independent review has been performed or certified.**

## Product boundary

The Individual Wealth Finder is public issuer-evidence discovery and official verification routing. It is not a personal investor/folio search, ownership verification, entitlement determination, or exhaustive nationwide discovery service. A public issuer-level match is a research lead only.

**Synthetic data only.** Reviewers must not enter PAN, Aadhaar, folio numbers, certificate numbers, DP/client IDs, bank details, signatures, OTPs, real shareholder names, real family details or private IEPF attachments.

## Existing automated evidence — not independent certification

GitHub Actions [run 52055392499](https://github.com/ashubagri/Varta/actions/runs/52055392499) completed SUCCESS on PR #169 head `e33452575744e88c27c2de5c81cb5f9d6330e5e0`.

Completed workflow steps include HTML/local-link checks, sitemap validation, Playwright installation, mobile/tablet checks and the Finder privacy/failure-state test.

The Playwright script `tools/test_individual_wealth_finder_browser.py` starts a **local HTTP server** from the checked-out repository. It is not a live GitHub Pages browser test. It tests 360, 390, 768, 1280 and 1366px; 14 synthetic scenarios; personal clue non-leakage into URL/request body/localStorage/sessionStorage; public CSV lookup; no-result, partial-source failure and clear/reset; labels, skip link, landmarks, focus indicator, polite live regions and contrast.

The Python unit-test workflow step is configured `continue-on-error` due known baseline failures. The overall workflow success must not be represented as a clean pass of that unit suite.

Exact-main Pages deployment run 51927798790 succeeded on main SHA `bd012745047c529006a6ddcc92ec378c5cb03a49`. Static live fetch confirmed content, canonical and robots metadata. Live interactive browser testing remains outstanding.

Relevant files:
- `individual-wealth-finder.html`
- `tools/test_individual_wealth_finder_browser.py`
- `tools/fixtures/individual-wealth-finder-synthetic-scenarios.json`
- `tools/check_mobile_pages.py`
- `data/forgotten-shareholders/issuer-security-history.csv`
- Consolidated register in PR #169.

## A. Independent privacy review

Reviewer must be independent of implementation and evidence preparation. Inspect deployed source and runtime.

1. Trace every browser request while entering/submitting synthetic personal clues.
2. Confirm holder name, family name/relation, former city/address, certificate-era clue, holder status and holding type never appear in URL/query/fragment, request body, headers, cookies, local/session storage, IndexedDB, service-worker caches, analytics, third-party requests, logs or exports.
3. Confirm only the optional company clue selects public issuer-register lookup; private clues do not participate in matching.
4. Inspect console, network requests, logs available to reviewer and exported CSVs for clue exposure.
5. Inventory third-party scripts, fonts, CDNs, analytics and embeds; assess necessity, privacy, licensing and supply-chain risk.
6. Confirm no server-side personal-data collection, account creation, lead capture or personal-record API has been introduced.
7. Test clear/reset and reload; confirm clues do not persist.
8. Confirm error/partial-source states do not echo private clues.
9. Verify disclosures accurately explain scope and that issuer matches are leads, not proof of ownership or entitlement.

Evidence required: exact SHA/URL; browser/version; redacted request inventory with synthetic sentinels; storage/cookie/cache checks; third-party inventory; test cases; findings/severity/reproduction/remediation/retest; independence declaration and signed outcome.

## B. Independent false-positive and identity review

Use synthetic records only. Test at least:
1. Duplicate and near-identical issuer names.
2. Legal suffix differences that must not merge distinct entities.
3. Supported historical alias versus unsupported alias.
4. Similar CINs and one-character mismatch.
5. Similar ISINs or wrong security class.
6. Same issuer display name across exchanges with different scrips.
7. Conflicting dates/statuses (Suspended vs De-listed) without an operative exit order.
8. Successor/merger mapping without primary scheme/depository evidence.
9. No-result state: must say not found in the searched public registers, not “no shares exist”.
10. Partial-source failure: incomplete coverage must be disclosed.
11. Public issuer match plus private clues: no ownership/entitlement inference.
12. CSE 217-company notice inclusion: no inferred individual effective delisting date.
13. Active SEBI ISIN plus historical exchange delisting: no assumed continuity.
14. Issuer-level IEPF filing index: no implication or disclosure of investor-wise record.

Evidence required: synthetic fixture ID; expected and actual result; false-positive/false-negative/misleading state classification; primary evidence needed; severity/reproduction/remediation/retest; independence declaration and signed outcome.

## C. Independent accessibility review

Use WCAG 2.2 AA as the review target; automated checks alone do not establish conformance.

1. Keyboard-only completion, logical focus order, visible focus and skip link.
2. Screen-reader checks with at least one desktop screen-reader/browser pairing and one mobile assistive-technology pairing where available.
3. Labels, instructions, required/optional semantics, error associations and accessible names.
4. Loading, results, no-result and partial-source error announcements.
5. Heading order, landmarks, link purpose and table/list semantics.
6. Text/non-text contrast and focus indicator contrast.
7. 200% zoom and narrow reflow without loss of content/function.
8. Touch target sizing, orientation and responsive navigation.
9. Hindi/Marwari language tags, reading order and native-language editorial quality.
10. Reduced motion and browser text enlargement where available.

Evidence required: exact SHA/URL; browser/OS/assistive-technology versions; viewports/zoom; WCAG criterion or usability issue; severity/reproduction; redacted notes/screenshots; remediation/retest; independence declaration and signed outcome.

## Reviewer sign-off (one separate copy per discipline)

| Field | Entry |
|---|---|
| Discipline | Privacy / false-positive / accessibility |
| Reviewer and organisation | Reviewer supplied |
| Independence | Disclose any employment, financial or implementation relationship |
| Exact SHA and deployed URL | Record both |
| Date and environment | Browser, OS, tools, assistive technology |
| Scope | Each item completed or omitted |
| Evidence | Redacted logs, synthetic fixture IDs, screenshots and reproduction steps |
| Findings | Severity, affected component, evidence and recommended action |
| Retest | Pass/fail and exact SHA |
| Outcome | Pass / Pass with conditions / Fail / Unable to assess |
| Declaration | Reviewer confirms work was performed independently |
| Signature | Signed or verifiable approval record |

## Acceptance rules

- A reviewer cannot sign off work they did not personally inspect.
- CI, internal developer review and this handoff are not independent human review.
- Critical/high privacy leaks or material false-positive/entitlement implications block acceptance.
- Accessibility findings must be dispositioned; unresolved barriers must be explicitly documented.
- Review applies only to the exact SHA and deployed artifact inspected; material changes require retest.
- Do not merge or deploy a candidate solely to obtain reviewer sign-off; obtain explicit release approval.
- If any mandatory gate is open, final status is **NOT ACCEPTED**.

## Current execution blockers

- TinyFish wallet balance: `-$0.424`; live interactive browser session cannot start until the user funds the wallet.
- Connected Browser in Chat mode can list/read tabs but cannot control a browser session.
- No independent reviewers have been identified or engaged in this evidence set.
- Search Console integration supports inspection but not URL-indexing requests; no new indexing request has been submitted.
