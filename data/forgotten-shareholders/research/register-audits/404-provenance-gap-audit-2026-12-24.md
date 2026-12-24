# VARTA — 404-row provenance gap audit and first remediation pass

**Audit date:** 2026-12-24  
**Production snapshot:** `main` at `28dd4cfd42024044f71437b6bbca292653bd181e`  
**Scope:** two configured direct-provenance gaps identified in the 39-register Finder audit. This is a row-level gap inventory, not a claim that sources were found or that the Finder is accepted.

## Reconciled denominator

| Gap cohort | Rows | Classification |
|---|---:|---|
| `issuer-year-coverage.csv` missing `document_url` | 335 | 331 Not yet checked; 5 access restricted |
| `issuer-rta-contact-directory.csv` missing both evidence and secondary source URLs | 68 | Historical notice-name rows; no current RTA recipient established |
| **Total distinct affected rows** | **404** | No URL guessed or fabricated |

The RTA cohort is counted by **row**, not by empty cell: each affected row has both URL fields empty, so two blank cells in one row count as one affected row. The 68 records are historical SEBI 1999 notice-name leads; the notice is not evidence of a current legal issuer, an RTA appointment, or a current contact route.

## Row-level register

The companion CSV `404-provenance-gap-register-2026-12-24.csv` lists every affected row with its source-file row number, VARTA ID, issuer/notice name, FY where applicable, missing field, observed status, classification and next action. Row numbers refer to the exact main snapshot above.

## First remediation decisions

1. **Do not backfill a generic MCA service page as an issuer-specific annual-report URL.** It is a service route, not the report itself.
2. For the 331 unsearched rows, discover exact issuer-period annual reports through issuer and exchange public filings. Where identity is uncertain, resolve CIN/legal identity first.
3. For the five access-restricted rows, preserve the access blocker. Do not bypass authentication, payment, CAPTCHA or portal controls.
4. For the 68 historical RTA rows, do not attach the historical SEBI notice as an RTA source. First establish the legal issuer and current status; only then identify a current investor-service/RTA source.
5. Keep annual-report review status separate from identity/security source triage. A source pointer to an issuer identity document does not mean an annual report was reviewed.

## Additional exceptions retained

- **HLE-0061:** `historical-listing-evidence.csv` has a blank optional `last_reviewed` field. The row has CSE primary source URLs and a 2026-12-15 review date in adjacent evidence context, but the dedicated field remains blank. Do not auto-fill it without recording the exact review event and reviewer.
- **VFS-0116 / SEC-0070:** the CSE scrip 15210 observation and the same-name SEBI ISIN directory entry `INE545401015` are separate source observations. No primary issuer/depository bridge currently proves they are the same security. Keep the ISIN-to-scrip relationship unresolved; do not join or promote it to verified lineage.

## Reproducibility

- Source files and exact Git blob SHAs are captured in the audit commit/handoff.
- CSV row counts were parsed from the exact `main` files; blank checks are whitespace-trimmed.
- The gap register is generated deterministically from the two source CSVs; no network retrieval, external provider, model, package, or investor personal data was used.
- This remediation pass **classifies** the gaps and creates a review queue. It does not close them by inventing source evidence.

## Exit status

**404 gaps enumerated; 0 source links fabricated; 0 annual reports newly verified; 0 current RTA appointments newly verified.** Next work is issuer-by-issuer primary-source retrieval with exact source title, publication/filing date, retrieval date, issuer identity key, and access outcome.
