# Execution delta — 18 December 2026: national MCA retry repair and research queue cleanup

**Repository:** https://github.com/ashubagri/Varta  
**Authoritative branch:** `main`  
**Scope:** Record only verified repository and workflow events from this execution. This is not a completion certificate.

## Completed repository changes

- PR [#75](https://github.com/ashubagri/Varta/pull/75) merged as `0365e306ece2f822d42bb5007798b65eb658d768`. It catches `http.client.IncompleteRead` as a transient OGD response failure and retries it using the existing bounded backoff policy. A mocked regression test covers an interrupted response followed by a valid response.
- PR [#72](https://github.com/ashubagri/Varta/pull/72) merged as `079e2b929365f27aedc92aa5147da75fc84e51c0`. The 70-name SEBI cohort resolver now has an explicit manual full-cohort refresh mode and atomic last-good checkpoint writes. This remains a candidate resolver, not legal identity verification.
- PR [#70](https://github.com/ashubagri/Varta/pull/70) merged as `ddb283854a083d1dc6344d8066f57ec0a0b77b56`. It adds CSE notice serials 21–24 cross-check evidence. Four records remain partial: operative delisting orders/effective dates, CIN/name histories, successor securities and claim routes were not established.
- PR #73, the planning-only national ingestion specification, was closed as superseded by the implemented importer in PR #74 and retry repair in PR #75.

## Verified workflow results

- PR #75 site checks: run [50293856030](https://github.com/ashubagri/Varta/actions/runs/50293856030) — success.
- Main-branch site checks after PR #75: run [50294371858](https://github.com/ashubagri/Varta/actions/runs/50294371858) — success.
- GitHub-to-GitLab mirror after PR #75: run [50294371805](https://github.com/ashubagri/Varta/actions/runs/50294371805) — success.
- GitHub Pages deployment after PR #75: run [50294370102](https://github.com/ashubagri/Varta/actions/runs/50294370102) — success.
- The PR #72 site-check run [50291232219](https://github.com/ashubagri/Varta/actions/runs/50291232219) — success.
- PR #70 site-check run [50286771433](https://github.com/ashubagri/Varta/actions/runs/50286771433) — success before merge.

## National MCA import: actual state

- Failed manual run [50292684835](https://github.com/ashubagri/Varta/actions/runs/50292684835) verified its first page: 5,000 rows at offset 0, against an API-reported total of 3,738,721.
- Its artifact `mca-national-company-master` (artifact ID `17225161103`) was downloaded and inspected. It contains the first page and a resumable manifest with `status: in_progress`, `next_offset: 5000`, and the expected source total.
- The first run failed on an HTTP `IncompleteRead` while reading the next page. PR #75 repairs the retry handling.
- **The national import has not been rerun after the repair and is not complete.** Resume from run ID `50292684835`, page size 5000, max pages 0, using the manual workflow dispatch. The connected GitHub actions available during this execution expose run inspection and artifact download, but not workflow dispatch.
- The OGD source is a historical snapshot whose published data cutoff is 03-Nov-2023. A successful snapshot would not be a current company register or a complete historic BSE/NSE issuer universe.

## Research and product work still open

- Reconcile the 70-name SEBI cohort into legal entities using primary CIN/name-change evidence; candidates are not verified identities.
- Complete the CSE 217-name notice research beyond the currently documented serial batches; retrieve operative orders and effective dates, not only index status.
- Reconcile BSE/NSE and regional exchange historical admission, suspension, delisting and security continuity using primary exchange/depository/issuer evidence.
- Review annual reports issuer-by-issuer and FY-by-FY. The latest audit shows a large unreviewed queue; inaccessible/login/paid documents must remain access-restricted, not treated as negative findings.
- Verify public issuer-level IEPF disclosures and distinguish them from original MCA IEPF-2/IEPF-4 filing history. Restricted investor-wise data must not be collected or published.
- Build sourced corporate-action and successor-security chains before displaying calculated share quantities. No calculation establishes ownership or entitlement.
- Complete full end-to-end acceptance for IEPF search, company history, corporate-action calculator, local certificate OCR privacy/cancellation, and claimant guidance; the existing MVP matrix still lists manual, mobile, accessibility and error-state tests as open.
- Google Search Console indexing, GA4 and GTM account-side configuration are not established by repository CI or sitemap validation. No claim is made that Google indexed the pages.

## Release rule

Do not mark the Forgotten Shareholders project complete until the national snapshot (or a documented official-access limitation), research denominators and evidence coverage, claimant workflows, privacy review, and current deployment checks are independently verified. Missing or restricted records must remain explicitly unresolved; do not manufacture completeness.
