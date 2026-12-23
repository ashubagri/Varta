# Individual register audit — CSE 217 OGD company-master candidates

**Audit date:** 23 December 2026 (IST)  
**Audited main baseline:** `f66d01667b486793411a049baf5567f9ede6fb4a`  
**Register:** `data/forgotten-shareholders/cse-217-ogd-company-master-candidates.csv`

## Notice crosswalk

- CSE source register `cse-2023-rule21b-delist.csv`: 217 notice rows, 217 unique serial numbers and 217 unique CSE scrip codes.
- OGD candidate register: 228 candidate rows, 217 unique `cse_research_id` values, 217 unique notice serials and 217 unique CSE scrip codes.
- All 217 research IDs reconcile to the CSE notice by serial, scrip code, historical company name and notice reference. No notice-to-candidate crosswalk mismatch was found.
- The 228-row denominator is larger than 217 because 11 CSE research IDs have two OGD name candidates with different CINs. These are separate candidate records, not additional CSE notice issuers.
- Match status distribution: 109 “No match across conservative name variants”; 100 “Alias-variant candidate — manual legal-identity review required”; 19 “Exact-name candidate — verify CIN and issuer identity”. No row is labelled as a verified legal identity.

## Eleven multiple-CIN candidate groups

ALEXCON EXTRUSIONS; INDO BRITAIN AGRO FARMS; INDO VANILLON CHEMICALS; JERSEY INDIA; NORTECH INDIA; NOVA ELECTRO MAGNETICS; PARAKARAM TECHNOFAB; POLAR MARMO AGGLOMERATES; RAJASTHAN BREWERIES; REAL VALUE APPLIANCES; WESTERN INDIA SHIPYARD.

Each group has two same/near-same OGD company-name candidates but different CINs. The CSE scrip/name notice does not identify which OGD candidate, if either, is the historical listed legal issuer. Do not auto-select one based on name similarity, state, ROC or status. Preserve both as unresolved candidate leads pending primary MCA incorporation/name-history evidence and exchange/security records.

## Source metadata and freshness

All 228 rows point to the data.gov.in Company Master Data catalogue and resource ID `4dbe5667-7b6b-41d7-82af-211562424d9a`. The source metadata reports API update `2026-10-13T09:47:32Z`, while the published source data cutoff is `2023-11-03`. Local synchronization observations are dated 18-Dec-2026. The API metadata update must not be misrepresented as a 2026 company-master data cutoff; the underlying source vintage remains 03-Nov-2023.

## Audit conclusion

The CSE notice-to-candidate crosswalk is structurally reconciled for all 217 notice entries. The 228 OGD rows are **candidate matches only**: 109 notice issuers have no candidate, 100 are alias candidates and 19 are exact-name candidates requiring CIN/legal-identity review. The 11 multiple-CIN groups are explicit ambiguity controls. This is not a verified issuer identity, listing, security continuity or successor register. No holder-level ownership or entitlement is inferred.
