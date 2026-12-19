# VARTA issuer-research coverage audit — 19 December 2026

**Repository:** `ashubagri/Varta`  
**Branch inspected:** `main`  
**Main SHA at audit:** `259773bfe8b737aec2896431dd39714ff756f1cd`  
**Scope:** public issuer-level research registers only. No investor-level IEPF-4 records or personal claimant data were accessed.

## Verified coverage counts

| Register | Current rows | What the count means | What it does not mean |
|---|---:|---|---|
| CSE 217 notice cohort | 217 distinct notice IDs | The source queue has 217 notice serials | Not 217 verified legal entities or completed claims |
| MCA OGD candidate output for CSE cohort | 228 candidate rows | 217 IDs produce 228 candidate rows because 11 IDs have two candidate rows each | Not 228 distinct issuers; candidates are not legal-identity decisions |
| MCA candidate exact-name status | 19 | Exact-name candidate rows awaiting CIN/legal identity verification | Not 19 verified issuer matches |
| MCA candidate alias status | 100 | Alias-variant candidates requiring manual legal-identity review | Not 100 verified name changes or same-entity links |
| MCA candidate no-match status | 109 | No conservative name-variant candidate returned | Not evidence that the issuer does not exist in MCA |
| Issuer verification register | 124 | Issuer-level verification work records currently present | Not 124 fully verified issuer histories |
| Issuer security-history register | 102 | Identifier/history evidence records currently present | Not 102 fully reconciled security chains |
| Annual-report workqueue | 352 | Issuer-year research rows | Not 352 reports reviewed |
| Annual reports reviewed | 16 | Actual report review rows marked reviewed | Not full annual-report coverage |
| Annual reports access-restricted | 5 | Rows marked login/paid access required | Not evidence that reports do not exist |
| Annual reports not yet checked | 331 | Outstanding issuer-year rows | Work still required |
| IEPF issuer/form index | 140 | Issuer/form rows across IEPF-2 and IEPF-4 | Not 140 filings captured |
| Original issuer-specific IEPF filings captured in index | 0 | No original issuer-specific filing is currently marked verified/captured in this index | Does not prove no company filed; public disclosures may exist separately |

## Important data-quality finding

The CSE candidate CSV contains **228 rows but only 217 distinct notice IDs**. Eleven notice IDs have two candidate rows. This is intentional candidate multiplicity, not an issuer-count increase. The two candidates must remain separate until primary MCA name/CIN history or other primary evidence resolves them. In particular, do not count candidate rows as legal issuers or auto-select the first result.

The candidate resource's published underlying data cutoff is **3 November 2023**. Its catalogue metadata update date of 13 October 2026 is not the underlying data cutoff. Every candidate therefore carries a historical-source-vintage limitation and must be cross-checked against newer official records where relevant.

## Interpretation and required controls

1. Preserve each of the 217 original CSE notice IDs as the cohort denominator.
2. Preserve all 228 MCA candidate rows, including the 11 two-candidate cases; do not deduplicate on name alone.
3. Treat exact-name, alias and no-match as search outcomes, not legal conclusions.
4. Do not interpret an MCA company status or listed/unlisted field as a CSE/BSE/NSE trading or delisting event.
5. Do not infer CIN, ISIN, successor security, RTA, IEPF transfer or shareholder entitlement from fuzzy name matching.
6. Keep restricted IEPF investor-level datasets outside the public repository.
7. Annual-report rows count as reviewed only after the actual report and relevant sections are retrieved and inspected.
8. An inaccessible report or failed portal search is an access limitation, not a negative filing finding.

## Next work in priority order

1. Resolve the 11 multi-candidate notice IDs with primary legal-name/CIN history.
2. Review the 109 no-match notice IDs manually against official MCA historical records and issuer/exchange archives; do not relax matching thresholds to force a match.
3. Verify the 19 exact-name candidates and 100 alias candidates using primary records before upgrading any identity status.
4. Expand annual-report review from 16 of 352, preserving the five access-restricted rows and 331 unchecked rows as separate categories.
5. Complete issuer-level IEPF-2/public-disclosure research only for identity-resolved issuers; the 140 original IEPF filing rows remain unverified in the index.
6. Continue security/ISIN lifecycle and RTA evidence only after issuer identity is resolved.

## Live website and CI checkpoint

At the time of this audit, GitHub Pages deployment for main SHA `259773bfe8b737aec2896431dd39714ff756f1cd` completed successfully (run `50522963852`). VARTA site checks passed (run `50522965065`) and the GitLab mirror succeeded (run `50522965025`). The public homepage is discoverable at https://ashubagri.github.io/Varta/index.html.

These results verify the deployment workflow and site checks for that SHA; they do not verify Google Search Console indexing or completeness of the research database.

## Completion definition

VARTA's Forgotten Shareholders research stage must not be marked complete until the national issuer universe has a lawful, reproducible coverage denominator; identity conflicts and source vintages are resolved or explicitly classified; annual-report and issuer-level IEPF checks are completed or individually access-classified; security/ISIN and corporate-action histories are source-backed; and every public recovery tool passes privacy, evidence-provenance and functional tests. Unknown records must remain visibly unresolved rather than being silently marked complete.
