# Independent human review — Individual Wealth Finder

This checklist is a review instrument only. It is not evidence that a review has occurred.

Repository: https://github.com/ashubagri/Varta  
Live Finder: https://ashubagri.github.io/Varta/individual-wealth-finder.html  
Exact deployed SHA reviewed: [reviewer completes]  
Reviewer name, role, organisation and independence/conflict declaration: [reviewer completes]  
Review date and report URL: [reviewer completes]

The reviewer must be a genuinely independent human who did not develop the feature or author its internal acceptance report. CI, CodeQL, AI assessment and internal self-review are not independent sign-off. Use synthetic clues only; never enter real investor identifiers, PAN, Aadhaar, OTP, bank details, signatures or full folio/DP-client identifiers.

## Privacy checks
- [ ] Holder name, name variants, family relation, old address and certificate/folio clues remain local and are not transmitted.
- [ ] Only company name is used to search public issuer registers.
- [ ] No private clues appear in URL, request headers/bodies, referrer, cookies, local/session storage, analytics, logs, telemetry or public Git.
- [ ] Clear/reset removes local clues and residual state.
- [ ] No sensitive identifiers are solicited; no CAPTCHA, login or restricted investor data is bypassed.
- [ ] Privacy notice accurately explains local-only clues and official hand-offs.

## False-positive and product-claim checks
- [ ] Issuer result is described only as a research lead, never proof of ownership or entitlement.
- [ ] No result is not described as proof no holding exists.
- [ ] Same-name entities are distinguished using CIN/security evidence.
- [ ] Former names, mergers, successor issuers, ISINs and corporate actions are linked only on primary evidence.
- [ ] Conflicting, partial, stale, inaccessible and unverified evidence is visibly labelled.
- [ ] Match rationale is transparent and does not overstate confidence.
- [ ] No claim of exhaustive nationwide personal-investor discovery.
- [ ] Synthetic common-name, duplicate, alias, old-address, joint-holder, deceased-holder and false-positive cases behave safely.

## Provenance checks
- [ ] All 39 configured public registers are listed with reproducible individual row counts.
- [ ] Mixed rows, unique issuers, aliases and investors are not conflated.
- [ ] Sources include publisher/title/URL and publication date/page/row where available.
- [ ] Source-vintage dates are distinguished from retrieval/check dates.
- [ ] Missing URLs, stale sources, incomplete denominators and restricted coverage are disclosed.
- [ ] Primary-source conflicts remain conflicts until resolved.

## Accessibility and security checks
- [ ] Keyboard-only journey, visible focus, logical order and skip link work.
- [ ] Labels, instructions, errors and live result announcements are accessible.
- [ ] Screen-reader journey is usable and does not leak private clues.
- [ ] WCAG 2.2 AA contrast, focus, zoom/reflow, touch targets and mobile/tablet/desktop are checked.
- [ ] Unsafe source URLs are rejected; malformed CSV, partial outage, no-result and error states fail safely.
- [ ] No sensitive query data leaks through console, error reporting or telemetry.
- [ ] Hindi/Marwari help remains accurate and preserves product/privacy boundaries.

## Reviewer evidence and decision
Attach reproduction steps, browser/device/assistive technology, exact SHA, synthetic-only screenshots/recordings, network/storage inspection, findings with severity, remediation and retest results.

Overall decision: [ACCEPT / ACCEPT WITH CONDITIONS / REJECT / INSUFFICIENT EVIDENCE]  
Critical/high findings: [reviewer completes]  
Residual risks: [reviewer completes]  
Attestation: I independently inspected the exact deployed SHA, performed the checks recorded in my report, disclosed relevant conflicts and did not rely solely on internal automated tests or AI-generated assessment.  
Reviewer signature/name/date: [reviewer completes]

Maintainers must not fill in reviewer identity, findings, signature or acceptance. Keep the release gate open until the independent human report is received and linked from the final acceptance report.
