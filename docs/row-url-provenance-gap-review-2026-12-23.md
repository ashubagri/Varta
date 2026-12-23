# VARTA 39-Register Row URL-Provenance Gap Review

**Audit commit:** \`7b8eadc876b43234adb155dbd5115ab1ae09f240\`  
**Source snapshot:** main \`28dd4cfd42024044f71437b6bbca292653bd181e\`  
**CI run:** \`51398598843\`  
**Scope:** offline syntactic inspection of URL-bearing cells only. No network requests, redirects, page retrieval or publisher verification were performed.

## 1. Structural baseline

- 39 of 39 configured CSV files found.
- 2,465 source rows inspected.
- 39 exact-byte SHA-256 digests recorded.
- Zero header or row-width schema errors.
- 38 structural passes.
- One structural data-quality review: HLE-0061 in \`historical-listing-evidence.csv\` omits the trailing optional \`last_reviewed\` cell. The audit pads only its in-memory tuple; source bytes remain unchanged.
- Zero exact duplicate full rows and zero duplicate candidate-key groups after evidence-grain key refinement.

## 2. URL syntax and coverage metrics

| Measure | Result |
|---|---:|
| URL references parsed | 2,604 |
| Malformed URL authorities / embedded credentials | 0 |
| Non-HTTPS URL references | 0 |
| Non-empty URL-field cells containing no URL token | 11 |
| Rows in registers with URL columns but no URL value | 404 |

The 404 missing-URL rows are concentrated in:
- \`issuer-rta-contact-directory.csv\`: 68 of 71 rows have no URL value in its URL column. These may still contain contact details, but the evidence/source link for most entries is not recorded in that field.
- \`issuer-year-coverage.csv\`: 336 of 352 rows have no \`document_url\`. A coverage status or research note is not a substitute for a retrievable filing/document source.

These are coverage indicators, not proof that every row is expected to have a URL. They require review against the intended row grain and source policy.

## 3. Eleven cells containing citation text rather than a URL

The following source records have a populated URL-designated field, but its content contains citation prose and no URL token:

| Register | Record ID | Field |
|---|---|---|
| historical-listing-evidence.csv | HLE-0007 | source_url |
| historical-listing-evidence.csv | HLE-0022 | source_url |
| historical-listing-evidence.csv | HLE-0031 | source_url |
| historical-listing-evidence.csv | HLE-0032 | source_url |
| historical-listing-evidence.csv | HLE-0041 | source_url |
| historical-listing-evidence.csv | HLE-0042 | source_url |
| historical-listing-evidence.csv | HLE-0049 | source_url |
| historical-listing-evidence.csv | HLE-0050 | source_url |
| issuer-verification-register.csv | VFS-0012 | primary_source_urls |
| issuer-verification-register.csv | VFS-0045 | other_source_urls |
| issuer-verification-register.csv | VFS-0116 | other_source_urls |

No URLs have been guessed or substituted. The citation text should be retained as a research note/source description and a separately verified retrievable URL added only after the source is located and checked.

## 4. Interpretation and next steps

1. Resolve the 11 citation-text cells by locating the original public documents or exchange records and adding exact, reviewed URLs; otherwise explicitly mark the record as source-link unavailable.
2. Review the 68 RTA contact-directory rows with no URL metadata. A contact email/phone alone does not establish that the contact is current or official.
3. Review the 336 issuer-year coverage rows with no document URL. Record whether the filing was not found, not applicable, not yet checked, or available from a verified source; do not infer non-filing from an empty link.
4. Add register-specific URL expectations and freshness policies. Not every URL-bearing field should have the same policy.
5. Later run a controlled retrieval/availability check against official publishers only, with retrieval date, response status, final URL, source hash and page evidence. No such reachability check is part of this audit.

**Boundary:** URL syntax is not publisher authority, reachability, freshness, document authenticity, completeness, issuer identity, ownership or entitlement. No investor-level data is involved.
