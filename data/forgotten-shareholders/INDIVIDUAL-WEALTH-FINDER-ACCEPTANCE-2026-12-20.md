# VARTA Individual Wealth Finder — release acceptance report

**Report date:** 20 December 2026 (Asia/Kolkata)  
**Repository:** https://github.com/ashubagri/Varta  
**Scope:** Individual Wealth Finder only  
**Acceptance source SHA:** `e8af20fa5268e6554bda3fb9863cbf1c45a76077`

## Release-gate results

| Gate | Result | Evidence |
|---|---|---|
| Published GitHub Pages build and deployment | PASS | [Pages run 50657525321](https://github.com/ashubagri/Varta/actions/runs/50657525321) |
| Live interactive browser acceptance against the published site | PASS | [Live acceptance run 50657527846](https://github.com/ashubagri/Varta/actions/runs/50657527846) |
| Repository/site checks | PASS | [Site checks run 50657527886](https://github.com/ashubagri/Varta/actions/runs/50657527886) |
| GitLab mirror | PASS | [Mirror run 50657527803](https://github.com/ashubagri/Varta/actions/runs/50657527803) |
| CodeQL push analysis | PASS | [Push workflow run 50657526493](https://github.com/ashubagri/Varta/actions/runs/50657526493) |

The live acceptance workflow checked out the exact pushed source SHA, waited for that SHA's successful Pages deployment, and then exercised the published website. The site-check workflow completed compilation, HTML/local-link checks, sitemap validation, Chromium responsive checks, and the Finder privacy/failure-state browser suite.

## Acceptance matrix

1. **Entry and navigation — PASS.** Browser click-through from `forgotten-shareholders.html` to `individual-wealth-finder.html`; expected headings, main landmark and primary navigation verified.
2. **Responsive layout — PASS.** Live page checked at 390px mobile and 1366px desktop. The local Chromium suite additionally checked 360, 390, 768, 1280 and 1366px widths, including the Finder and related IEPF index.
3. **Language guidance — PASS.** Hindi and Marwari sections are present and checked in browser tests.
4. **Public issuer evidence — PASS, bounded.** The Finder loads its public issuer CSV registers; the local browser suite verifies all 39 of 39 configured public registers load in the healthy-source scenario. The coverage denominator for all Indian issuers/investors is unavailable and is explicitly disclosed in the UI.
5. **Company identity and historical names — PASS for tested fixtures.** Tests cover punctuation/legal-suffix normalization, historical aliases, selected predecessor/successor examples, Radico/Abhishek name lineage, and separation of same-display-name entities with distinct CINs. These fixtures do not establish complete historical coverage of every Indian issuer.
6. **Evidence traceability and unsafe-link handling — PASS for tested fixtures.** Result cards are checked for source titles and source links; a synthetic `javascript:` source is withheld rather than rendered as an active link.
7. **Privacy — PASS for synthetic tests.** Synthetic holder, family, address, company and certificate clues are checked for absence from URL, query strings, request bodies, browser local/session storage and cookies. The UI states that private clues are not sent to VARTA. No real personal identifiers were used.
8. **Failure and no-match behaviour — PASS.** Tests cover impossible issuer names, an unavailable CSV register, partial coverage messaging, unavailable-source status and reset/clear behaviour. A no-match is not presented as proof that no holding exists.
9. **Accessibility and usability — PASS for tested checks.** Tests cover associated form labels, keyboard skip navigation, visible focus, semantic landmarks, live status regions and selected WCAG AA text/button contrast checks.
10. **Official recovery routes — PASS as guidance and hand-offs.** The UI explains issuer/RTA-held shares, unpaid dividends, IEPF transfers, suspense/unclaimed accounts, demat/depository checks, physical folios, joint holders and deceased-holder/legal-heir cases, and links to official IEPFA, Common Landing Portal and MCA routes. These are guidance routes, not automated access to private investor records.

## Important product boundary — do not overstate

The Individual Wealth Finder is a privacy-first **public issuer-evidence discovery and official-search routing tool**. It is not a complete nationwide named-investor/folio search engine. VARTA does not have a complete public nationwide register of private investor names, folios or investor-wise IEPF records; such restricted/private data is not scraped, mirrored or inferred. A company-name or historical-name match is a research lead only. Ownership, folio identity, entitlement and dividend amount must be confirmed by the issuer/RTA, depository or IEPFA using its official process.

The 39/39 figure means all 39 configured public source registers loaded in the tested healthy-source scenario. It is **not** 39 of all Indian issuers, nor a nationwide investor-coverage percentage.

## Final verification notes

- Live browser test: real Chromium against the published GitHub Pages URL; synthetic clues only.
- Mobile/desktop live click-through: 390px and 1366px.
- Local browser regression suite: 360px, 390px, 768px, 1280px and 1366px; privacy, matching, historical aliases, duplicate-CIN separation, evidence links, unsafe URL rejection, no-result, partial-source failure, keyboard/accessibility checks and clear/reset.
- No live interactive TinyFish wallet was needed; the release gate ran through GitHub Actions.
- No claim is made that every Indian issuer, every historical company identity, every shareholder folio, or every recovery outcome has been discovered.

## Release decision

The tested acceptance gates above passed for the tested code and configured public-source coverage. This report intentionally limits the product claim to what the tests and accessible public sources demonstrate. The release should not be described as nationwide-complete personal shareholder discovery.
