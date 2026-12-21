# Individual Wealth Finder — 14:09 IST automation handoff

**Run date:** 2026-12-21 (Asia/Kolkata)  
**Latest main SHA fetched before this handoff:** `6b05d64adcf8029aae2fda3d01d75306013b3246`  
**Priority:** Individual Wealth Finder only  
**Acceptance:** NOT ACCEPTED — release gate remains open.

## Start-of-run repository inspection

- Repository: https://github.com/ashubagri/Varta (public; default branch `main`).
- Re-fetched latest commits and confirmed main head `6b05d64adcf8029aae2fda3d01d75306013b3246`.
- Inspected all 14 open PRs: #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #41 and #40. None was merged or modified.
- Inspected current main's latest commit and its parent handoff. The previous handoff is additive documentation only.
- No unrelated workflow was dispatched. Unrelated research workflows remain manual-dispatch only per the last workflow-file audit.
- Branch protection remains disabled per the previous main audit; required status checks are therefore not enforced as a branch rule.

## Exact-main workflow verification

Fetched workflow runs for exact SHA `6b05d64adcf8029aae2fda3d01d75306013b3246` (push event):

| Workflow | Run | Result |
|---|---:|---|
| Individual Wealth Finder live acceptance | [50752364804](https://github.com/ashubagri/Varta/actions/runs/50752364804) | success |
| VARTA site checks | [50752364837](https://github.com/ashubagri/Varta/actions/runs/50752364837) | success |
| Mirror GitHub repository to GitLab | [50752364830](https://github.com/ashubagri/Varta/actions/runs/50752364830) | success |

These are exact-head results for this SHA. No new Pages deployment run was present in the returned push-event workflow list for this SHA; the prior handoff records a Pages deployment for its parent SHA only. Do not transfer that parent deployment result to this SHA. The combined commit-status endpoint returned no separate status entries.

## Fresh public-source lookup — 21 December 2026

1. MCA IEPF-related services currently lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, the Search Unclaimed/Unpaid Amount and Shares facility, and the nodal-officer directory:  
   https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
2. MCA IEPF FAQ confirms IEPF-2 as the statement of unclaimed/unpaid amounts; IEPF-4 as the statement of shares transferred and information about shares and unpaid/unclaimed dividends not transferred; and IEPF-5 as the claim application:  
   https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
3. The MCA's older online help describes Investor Name, a separate Father/Husband Name field, folio number, and DP ID/client ID/account number as investor-search clues. Because this guide is older, it is not sufficient to assert that the current UI has identical fields or steps; verify the live portal before publishing detailed walkthroughs:  
   https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf
4. PIB's 7-Aug-2026 release described the proposed Integrated IEPFA Portal 2.0 roadmap and planned November 2026 rollout:  
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=2296238
5. A 17-Nov-2026 Business Standard report quotes the IEPFA CEO as expecting Portal 2.0 rollout by March 2027. This is a reported expectation, not an official launch confirmation:  
   https://www.business-standard.com/industry/news/iepfa-to-upgrade-investor-claims-portal-targets-200-crore-in-disbursals-126111701349_1.html
6. PIB's 29-May-2026 release describes the Common Landing Portal as an entry point to sectoral search facilities for unclaimed financial assets. It must not be represented as one comprehensive investor database:  
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=2266714
7. PIB's investor guidance describes IEPFA search and claim routes; any fees or procedural claims in VARTA must be checked against current official instructions at publication time:  
   https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739

## Product and privacy implications

- Keep public issuer-level disclosures separate from investor-level personal lookup.
- Keep father and husband relationship clues distinct; never infer one from the other.
- Do not describe proposed Portal 2.0 features as live. Continue to link currently documented official services until an official launch and live service are verified.
- Do not ask for or store PAN, Aadhaar, OTP, bank details, signatures, full folio/DP identifiers or certificate images in public Finder systems.
- No restricted investor-wise IEPF data is to be ingested, scraped, or indexed.
- Absence from a VARTA public dataset is not evidence that no holding exists.

## Acceptance position and blockers

- Forgotten Shareholders navigation and responsive Finder journey have passed the live acceptance workflow on this exact main SHA.
- The current workflow success does not prove every required scenario has a complete independent end-to-end assertion.
- The 14 synthetic scenarios remain a catalogue requiring explicit browser assertions for expected result category, provenance/evidence state, confidence limitation, false-positive handling and official next step.
- Exact row counts, source vintage, retrieval timestamp and denominator availability still require a per-register coverage/freshness ledger for the 39 configured public registers. The number 39 is not a national denominator.
- Historical company-name, CIN, merger/demerger, ISIN and successor-security links still need primary-evidence reconciliation with conflicts visible.
- Independent privacy/false-positive review and complete accessibility/error/no-result acceptance remain outstanding.
- A Pages deployment for this exact SHA was not established by the returned workflow-run list in this run; verify the deployment and public live URLs before acceptance.
- No nationwide exhaustive discovery claim is permitted.

## Next action

1. Convert all 14 scenarios into browser-driven assertions for result class, evidence/provenance, confidence/limitations and official next step.
2. Build the public-register coverage/freshness ledger with publisher, title, source URL, publication vintage, retrieval date, row count, status and denominator availability.
3. Reconcile historical issuer and successor/security links only with primary evidence; preserve conflicts.
4. Verify Pages deployment and live mobile/desktop URLs against the exact current main SHA.
5. Re-fetch main before every edit, reconcile concurrent changes, and rerun full tests/CI/deployment against the resulting exact SHA.
6. Publish the final completion report only after all ten acceptance criteria pass.

No unrelated PR was merged or modified, no unrelated workflow was dispatched, no registrar was contacted, no email was sent, no claim was submitted, and no new automation was created.
