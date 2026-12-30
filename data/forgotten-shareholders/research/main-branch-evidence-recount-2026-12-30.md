# Individual Wealth Finder — main-branch evidence recount

**Checked:** 30 December 2026 (UTC)  
**Authoritative baseline:** `main` at `b986a004fa5dd1e59a35fc9f57e0b2b369aaa74f`  
**Purpose:** reconcile live main-branch workqueue counts and identify the next safe evidence-completion actions. This is a measurement/research note only. It does not change Finder matching, publish investor-level data, or mark any source verified.

## 1. Main-branch recount

Parsed the complete `data/forgotten-shareholders/issuer-year-coverage.csv` from the exact main SHA above (352 data rows):

| Annual-report status | Rows |
|---|---:|
| Not yet checked | 331 |
| Restricted / login or paid access required | 5 |
| Reviewed — official issuer annual report (dividend, IEPF wording, listing and RTA sections) | 5 |
| Reviewed — official issuer annual report (IEPF, dividend, listing and RTA sections) | 6 |
| Reviewed — official annual report (IEPF disclosure extracted) | 4 |
| Reviewed — primary NSE-hosted 77th Annual Report (Board Report and shareholder-information sections) | 1 |
| **Total** | **352** |

**Correction:** 16 rows are currently marked reviewed on main, not 14. The 331 unchecked and five access-restricted rows remain unchanged. The 16 reviewed rows are 16 issuer-financial-year workqueue rows, not 16 unique issuers. This is a register-status recount; no new annual report was reviewed in this run.

The same main snapshot contains 136 rows in `issuer-verification-register.csv`. These are evidence/issuer-candidate records, not a claim of 136 independently verified unique legal issuers.

## 2. 39-register provenance field audit

Parsed `individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` from main:

- 39 provenance audit rows, covering 39 distinct register filenames.
- 10/39 rows have no `primary_source_url` at register level.
- 39/39 have a populated retrieval/recheck date, source publication/cutoff field and row-lineage/coverage description.
- These are metadata completeness counts, not proof that each underlying row has primary evidence or that each linked source was re-opened today.

The ten register-level primary-URL gaps are:

1. `issuer-year-coverage.csv` — 352 issuer-FY queue rows; 331 annual reports unchecked, five restricted; 336 rows have no report URL; IEPF-2/4 issuer-specific verification remains incomplete.
2. `issuer-identity-evidence.csv` — candidate names and identity observations; unresolved CIN/name conflicts and secondary-only candidates must remain provisional.
3. `issuer-security-history.csv` — issuer/security lifecycle observations; Charms post-November-2026 depository/trading status and other ISIN/RTA gaps remain.
4. `historical-listing-evidence.csv` — listing/admission observations; conflicting or missing listing/security fields require original exchange evidence.
5. `delisting-evidence-register.csv` — 144 event rows remain unmapped to VFS IDs; batch/secondary leads and unknown dates must not be promoted to issuer-specific final outcomes.
6. `issuer-iepfevidence-register.csv` — mixed issuer-level IEPF evidence types; pre-transfer notices, schedules and no-dividend statements are not completed transfer evidence.
7. `nse-70-cohort-index-crosscheck-2026-12-11.csv` — exact-name-only cohort crosscheck; no-match does not establish absence of an NSE event.
8. `nse-delisting-committee-order-index.csv` — index entries require underlying order and operative-status evidence.
9. `nse-delisting-committee-orders-2016-2018.csv` — order-index rows require individual PDFs, operative dates, appeal/stay and issuer/security reconciliation.
10. `nse-delisting-committee-orders-2020.csv` — same order-level evidence gap for 2020 records.

**Important:** a blank register-level primary URL does not necessarily mean every row lacks a source; some files contain row-level URLs. Conversely, a populated URL does not prove source accessibility, accuracy, freshness or legal identity. Do not copy a generic source URL into these ten rows to make the metric appear complete. Each register needs an appropriate source profile and row-level lineage.

## 3. Next safe work queue — capability 1 only

Prioritise in this order:

1. **Annual-report workqueue:** take the 331 unchecked rows in bounded batches. For each row verify CIN/legal identity first; search issuer/exchange annual-report archives and MCA V3 public-document routes; record exact FY, document title, source URL, filing date/SRN where visible, page/section reviewed and reviewer/date. If access is blocked, preserve the restricted status and exact barrier. Never label an unlocated report “not filed”.
2. **IEPF evidence:** distinguish IEPF-2 public search observations, issuer aggregate disclosures and restricted IEPF-4 investor-level information. Do not infer individual claims from aggregate values or scrape restricted attachments.
3. **Historical security lifecycle:** resolve issuer/CIN, exchange scrip, ISIN, corporate actions, depository and RTA as separate evidence links. Keep the existing unresolved conflicts quarantined.
4. **39-register provenance:** replace each register-level metadata gap with a row-grain-appropriate source profile. Record publisher, source title, exact URL(s), publication/cutoff, checked date, coverage, accessibility, source lineage, and explicit limitations. Where evidence is distributed across row-level URLs, say so rather than inventing a single primary URL.
5. **Independent acceptance:** obtain independent privacy, false-positive/identity and accessibility reports against the actual release candidate; automated tests and implementer self-review do not count.

## 4. Privacy and measurement controls

- Public self-help remains free.
- Public enquiries must not request PAN, Aadhaar, OTP, bank details, signatures, full folio, DP/client IDs or complete certificate identifiers.
- Do not claim personal matches, ownership, entitlement, exhaustive nationwide coverage or guaranteed recovery from issuer-level data.
- Paid assistance requires a written scope, legitimate charges and terms disclosed before engagement.
- Measure verified issuer/security/successor coverage with explicit denominators; completed self-help tasks; privacy-safe enquiry count and quality; independently adjudicated false positives/conflicts; evidence freshness; and documented, consented recovery outcomes. Do not add analytics that capture identity clues or sensitive case details.

## 5. Release boundary

Main remains unprotected at the checked SHA. This note is a review-branch artifact only. Do not merge or deploy it, PR #175, or other candidates until branch protection is enabled, exact-head checks pass, all three independent reviews pass, provenance and historical conflicts are addressed, and post-merge production/live desktop/mobile verification is completed.

**No capability 2–8 expansion is authorised by this note.**
