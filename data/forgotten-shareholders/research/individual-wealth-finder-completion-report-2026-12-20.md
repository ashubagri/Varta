# VARTA Individual Wealth Finder — release acceptance report

**Report date:** 20 December 2026  
**Feature merge:** `0bb75fb6f8b5db26901d9afce972a4fbfe2ab500`  
**Merged PR:** [#126](https://github.com/ashubagri/Varta/pull/126)  
**Release scope:** Privacy-preserving public issuer evidence discovery and official personal-search hand-off.

## Executive result

The Individual Wealth Finder is implemented, merged to `main`, deployed through GitHub Pages and passed the repository's automated acceptance suite. It is accepted as a **public-source discovery and official-verification guide**.

It is **not** an exhaustive nationwide personal-investor matching database. Restricted investor-wise MCA/IEPFA data, authenticated investor records and private demat accounts are deliberately not accessed. A missing VARTA result is never proof that no holding exists.

## Live entry points

- [Individual Wealth Finder](https://ashubagri.github.io/Varta/individual-wealth-finder.html)
- [Forgotten Shareholders](https://ashubagri.github.io/Varta/forgotten-shareholders.html)
- [Public privacy and data-handling model](https://github.com/ashubagri/Varta/blob/main/data/forgotten-shareholders/research/individual-wealth-finder-privacy-model.md)

The live Pages content fetch returned both pages successfully on 20 December 2026. The Forgotten Shareholders page links to the Finder; the Finder links to its privacy model and official MCA, IEPFA, BSE, NSE, NSDL and CDSL routes.

## Implemented

1. **Entry and guided flow:** Forgotten Shareholders navigation leads to the Finder. The responsive flow accepts optional holder name, spelling variants, father/husband relationship, former locality, company clue, non-identifying certificate description, holding category and holder status.
2. **Privacy boundary:** Personal clues remain in browser memory only. They are not used for VARTA matching, sent in fetch URLs/bodies, persisted in browser storage, or written to analytics/logs. The company clue is the only search clue used against public issuer registers. Full PAN, Aadhaar, OTP, bank credentials, signatures, complete folio/DP IDs, certificate numbers and distinctive-number ranges are not requested.
3. **Public-source integration:** 39 fixed CSV registers are loaded from the repository.
4. **Coverage disclosure:** The release snapshot contains 2,821 rows: 2,731 issuer evidence/workqueue/candidate rows plus 90 source/access/exchange/RTA metadata rows. Four metadata registers are displayed but excluded from company-name matching. Counts are mixed records, not unique issuers or verified shareholder claims. No nationwide denominator exists.
5. **Evidence and matching:** Matching is limited to issuer legal-name and alias fields. Exact/normalized/distinctive-token reasons, matched field/value, CIN/ISIN/scrip identifiers, source title, publisher/evidence class, dates, source vintage, retrieval/review date, source locator, VARTA row number, confidence/identity rationale, limitations and next verification are shown where available.
6. **False-positive controls:** Private Limited and Limited are kept distinct. Duplicate display names with different CIN/issuer IDs remain separate and produce a warning; they are not silently merged.
7. **Evidence taxonomy:** Results normalize into Verified, Partial, Unresolved, Conflicting, Restricted / inaccessible and Not checked. Unverified is never promoted to Verified. Missing status is Not checked. A no-match remains Unresolved, not proof of absence.
8. **Source resilience:** Per-register counts, latest source/review dates and Loaded/Unavailable state are shown. Partial failures preserve other results and explicitly label coverage partial.
9. **Distinct recovery paths:** Issuer-held physical folios, unpaid issuer dividends, IEPF amounts/shares, suspense accounts, historical company/security events, demat/DP checks, joint holders and deceased-holder/legal-heir routes are distinguished. Personal searches are handed off to official services.
10. **Safety:** External evidence links require HTTPS; unsafe schemes, credentials, non-standard ports and localhost are rejected. Rendered CSV values are escaped. No CAPTCHA, login or access-control bypass is used.
11. **Privacy governance:** A public threat model documents data minimisation, consent, no server-side storage, future encryption/access-control requirements, retention/deletion, audit safeguards and mandatory review before any private backend.

## Public source coverage snapshot

The 39 fixed registers cover:

- Issuer dividend and public IEPF disclosures.
- Corporate-action and company-history events.
- Legal-name/successor events and identity aliases.
- Issuer identity, security/ISIN and historical listing records.
- Delisting/lifecycle evidence, including BSE, CSE and NSE records.
- SEBI historical public notice/debarment records.
- MCA OGD company-master candidates and Lok Sabha company-status crosswalks.
- IEPF issuer/form workqueues and issuer-year annual-report/IEPF-2/IEPF-4/suspense/RTA status.
- Issuer/RTA service routes and mandate evidence.
- Regional-exchange coverage, national source coverage, official data-access classification and RTA provider directory.

**Interpretation:** The 2,821 rows are mixed public evidence, candidate identity, issuer workqueue and metadata records. They must not be described as 2,821 verified issuers, individual investors or recoverable claims. Each row's source status and limitations remain visible.

## Validation and deployment

| Check | Result |
|---|---|
| Python unittest discovery | **161 passed** |
| HTML/local-link validation | Passed |
| XML sitemap validation | Passed |
| Site-wide responsive smoke | **87 checks across 29 pages and 3 widths** |
| Finder browser/Playwright | Passed at **360, 390, 768, 1280 and 1366 px** |
| 39 public register loads | All loaded in browser test |
| Duplicate-name / distinct-CIN fixture | Passed |
| Six-state evidence taxonomy | Passed, including Unverified → Unresolved |
| Unsafe `javascript:` URL rejection | Passed |
| Partial-source failure and no-result states | Passed |
| Clear/private-clue and network privacy tests | Passed |
| Keyboard/labels/contrast checks | Passed |
| GitHub Pages deployment | Successful |
| GitLab mirror | Successful |
| Live Pages content fetch | Both Finder and Forgotten Shareholders pages returned successfully |

Workflow records:
- PR-head full acceptance suite: [50585001463](https://github.com/ashubagri/Varta/actions/runs/50585001463)
- Main site checks: [50585284717](https://github.com/ashubagri/Varta/actions/runs/50585284717)
- Main push: [50585284020](https://github.com/ashubagri/Varta/actions/runs/50585284020)
- GitHub Pages build/deployment: [50585283236](https://github.com/ashubagri/Varta/actions/runs/50585283236)
- GitLab mirror: [50585284762](https://github.com/ashubagri/Varta/actions/runs/50585284762)

**Live interaction note:** The live pages were fetched successfully, but a separate metered live-browser interaction was not started because the connected browser wallet was below zero. The repository's Playwright suite did exercise the dynamic search, source loading, failure states and five Finder viewport widths. This distinction is retained rather than claiming an unperformed live interaction.

## Acceptance matrix

| Requirement | Release status |
|---|---|
| Forgotten Shareholders entry on mobile/desktop | Implemented; live page and navigation verified, responsive tests passed |
| Optional private clues without public transmission | Implemented and tested |
| All integrated lawful public issuer registers and exact coverage | 39 registers; live per-register counts/freshness/load state; no national denominator |
| Official personal investor search hand-off | Implemented; personal records remain on official portals |
| Explainable candidate evidence/confidence/limitations | Implemented; source fields and verification states exposed |
| Historical names, successor/security/corporate-action evidence | Integrated where available; conflicts and unverified links remain labelled |
| Separate dividend, IEPF, physical, suspense and demat routes | Implemented |
| No personal-data indexing/logging/URL leakage | Static and browser privacy tests passed; no backend personal store |
| Accessibility, links, no-result/error states, CI and Pages | Automated suite and deployment passed; live content fetch succeeded |
| Main commit and cross-device handoff | Merged and documented |

## Limitations and non-claims

- No exhaustive national coverage claim is made; there is no validated national denominator.
- Investor-wise IEPF attachments and private/authenticated investor records are not searched.
- VARTA does not establish personal ownership or verified entitlement. The issuer/RTA/depository/IEPFA must confirm the exact holder and security.
- Some public records are candidate, partial, unresolved, conflicting, restricted or not checked; the UI exposes those states.
- Hindi/Marwari translation content is not yet implemented.
- No private server-side client-data feature is enabled.
- No emails, registrar contacts, claim submissions or representations were made.

## Privacy and official verification

Personal investor searches must be completed by the individual through the official MCA/IEPFA service, issuer/RTA or authorised NSDL/CDSL/Depository Participant route. VARTA is an independent research/education tool, not a government portal or claim agent. It does not guarantee recovery or claim approval.

## Repository handoff

- Feature merge SHA: `0bb75fb6f8b5db26901d9afce972a4fbfe2ab500`.
- Completion report and post-merge handoff are committed to `main` in the subsequent report commit; see repository history for its exact SHA.
- Sole development priority remains Individual Wealth Finder: source freshness, source-link validity, privacy, accessibility and user-facing verification guidance. No unrelated VARTA work should resume until the user accepts this release.
