# VARTA cross-device handoff

Updated: 2026-12-18 (Asia/Kolkata)
Repository: https://github.com/ashubagri/Varta
Shared source of truth: `main`

## Synchronisation contract

Mobile ChatGPT sessions, desktop ChatGPT sessions, GitHub web edits and local working copies are not a single live editor. The durable handoff between them is the repository's committed state on GitHub `main`.

- Before starting a batch, fetch the latest `main` and inspect recent commits.
- Before committing, fetch `main` again and reconcile any newer commit.
- Commit/push all durable research, code and progress-log changes to this repository.
- Never assume uncommitted edits on another device are visible. They become shared only after being committed and pushed.
- Keep parallel research streams in disjoint files or isolated branches. Do not overwrite another stream's file.
- Do not force-push. On conflict, preserve both sets of work, re-fetch, reconcile, test and then commit.
- Batch coherent work to avoid repeatedly restarting CI and Pages.
- Keep personal investor information and investor-wise IEPF-4 material out of public files.

## Latest verified repository handoff

Latest commit observed from the repository commit search at this handoff:
- Commit: `316ef5f100713be020c038c7c39a7b0ced6334ce`
- Message: `Document MCA open datasets and IEPF claim routing evidence`
- URL: https://github.com/ashubagri/Varta/commit/316ef5f100713be020c038c7c39a7b0ced6334ce
- Research note: https://github.com/ashubagri/Varta/blob/main/data/forgotten-shareholders/mca-open-dataset-expansion-2026-12-18.md

This SHA is the latest commit observed during the 18-Dec-2026 cross-device synchronisation pass. Always fetch `main` again before relying on it; a later mobile or desktop commit may already exist.

## Current workstream handoff

| Workstream | File ownership rule | Next action |
|---|---|---|
| MCA identity / OGD | `data/forgotten-shareholders/mca-*` and importer-specific files | Establish official CAT-1 resource/API identifiers; ingest lawful company-master data; preserve exact CIN/name events and source vintage |
| Exchange lifecycle | Separate `exchange-lifecycle-*` files | Collect primary BSE/NSE/regional exchange security and operative order evidence; distinguish suspension, revocation/restoration, delisting and relisting |
| Annual reports | Separate issuer-year batches/register shards | Retrieve actual reports; record page-level evidence and classify each of the 350 checks |
| Public IEPF-2 | Issuer-level search evidence only | Use lawful public nodal/issuer search where exact legal identity is resolved; never infer no filing from a failed search |
| Corporate actions / successor securities | Separate issuer/security evidence files | Require primary scheme, exchange, depository, issuer or RTA evidence before mapping successors |

## Known baseline and limitations

- Starter cohort checkpoint: 70 names; national expansion is not yet complete.
- Annual-report workqueue: 350 issuer-year checks; not complete.
- IEPF workqueue: 140 form checks; not complete.
- The latest inspected OGD scheduled run succeeded but processed zero new issuer rows because the existing 70-row checkpoint was already complete. Do not call that national ingestion or a failed run.
- MCA's IEPF-2/IEPF-4 internal datasets are restricted; only lawful public issuer-level outputs may be used. Investor-wise IEPF-4 records must not be collected or published.
- No inference of shareholder entitlement may be made from a matching successor-company name alone.

## Batch completion log

Add one entry after each coherent committed batch:
- Date/time and timezone
- Main SHA fetched before work
- Exact files added/changed
- Record counts by evidence status (verified, partial, unresolved, conflicting, restricted/inaccessible, not checked)
- Source URLs, titles, publication/effective dates, retrieval dates and page/row references
- Hashes for downloaded source documents where feasible
- Targeted tests and results
- Commit SHA and URL
- CI, Pages deployment and live URL verification state

## How to resume on either device

1. Open https://github.com/ashubagri/Varta.
2. Switch to `main` and refresh/fetch the latest commits.
3. Read this handoff and the latest execution-delta note in `data/forgotten-shareholders/`.
4. Check GitHub Actions before starting a new batch.
5. Choose a workstream whose files are not being edited elsewhere.
6. Commit validated work to `main` (or a dedicated branch followed by a reviewed merge); then update the handoff in the same coherent batch.

This file is a coordination aid, not evidence of project completion or of any issuer-level fact.


## Individual Wealth Finder priority handoff — 2026-12-20 22:07 Asia/Kolkata

- Priority: Individual Wealth Finder only. Other VARTA feature, case-study, issuer-research, hydrogen-archive, SEO and cosmetic work is paused pending acceptance.
- Main SHA fetched before this handoff edit: `f1dee1309cac63fc1be3c13ff275a45647ffb895`.
- Official-source register update: added the IEPFA Investor Search Facility as an official personal-search hand-off. The row records the documented search modes (PAN; basic information such as name/DOB; company plus demat ID/folio), makes clear that the service is not a bulk public dataset, and prohibits VARTA from collecting credentials/identifiers or mirroring investor results. Source URLs and review date 2026-12-20 are included in `official-data-access-register.csv`.
- The Forgotten Shareholders page links directly to `individual-wealth-finder.html`; the Finder page's public register adapters fetch issuer-level CSVs only. Personal clues remain browser-tab-only and are not placed in URLs or analytics.
- GitHub state at review: 12 open PRs; unrelated PRs left untouched. Latest main prior to this batch was `da392af38ff8df94579937ee68c9ab2c6bdfd899`.
- Prior Pages deployment for that main SHA: run 50631476782, build and deploy jobs successful. The new source-register commit did not yet have an associated push workflow run when checked. Live Pages requests could not be independently retrieved in this run (web fetch returned inaccessible; container DNS lookup failed). Do not claim fresh live mobile/desktop verification.
- ChatGPT automations paused: IEPF Filing Watch and Hydrogen Archive Updates. Individual Wealth Finder remains enabled. Other already-paused automations remain paused.
- Files changed in this batch: `data/forgotten-shareholders/official-data-access-register.csv` (new official IEPFA search row); this handoff file (this entry).
- Next action: verify the new main push and site-check/Pages runs; then independently verify the live Forgotten Shareholders → Individual Wealth Finder path on mobile and desktop and close any remaining acceptance gaps. Do not resume unrelated work before all ten acceptance criteria pass.


## Individual Wealth Finder live release verification — 2026-12-20 22:12 Asia/Kolkata

- Main SHA fetched before this handoff update: `af31f24ba97304a87c2770a400b4d9ed67c61d6f`.
- Current release workflows for this SHA:
  - VARTA site checks run 50651460388: success. The job completed Python compilation, `python -m unittest discover -s tools -p 'test_*.py'`, static HTML/local-link validation, XML sitemap validation, real Chromium viewport checks and `tools/test_individual_wealth_finder_browser.py`.
  - Finder browser test step explicitly exercises 360, 390, 768, 1280 and 1366px widths; Hindi/Marwari guidance; labelled controls; keyboard skip navigation; live regions; WCAG AA contrast; browser-only clue handling; no URL/storage/cookie/request-body leakage; fixed public CSV fetches; no-result state; legal-suffix and historical-name matching; duplicate CIN separation; unsafe javascript: source URL rejection; 39/39 source-register coverage; partial-source failure state; and clear/reset.
  - Pages deployment run 50651458985: build, deploy and report-build-status jobs all succeeded.
  - Push workflow run 50651460097: success.
  - GitLab mirror run 50651460386: success.
- Live published-page retrieval completed with TinyFish Fetch Content (2026-12-20): both `https://ashubagri.github.io/Varta/forgotten-shareholders.html` and `https://ashubagri.github.io/Varta/individual-wealth-finder.html` returned HTTP-success content extraction with no per-URL errors. The Forgotten Shareholders page contains the Individual Wealth Finder entry card/link; the Finder page contains its heading, privacy explanation, Hindi and Marwari content, public-evidence scope disclosure, official IEPFA/Common Landing Portal/MCA/NSDL/CDSL hand-offs and no-ownership/no-entitlement disclaimers.
- Limitation: this fetch verifies live published content and the link journey in the extracted page content, but does not exercise the live click path or live responsive rendering. A real interactive browser acceptance run was attempted and not started because the connected TinyFish wallet balance is negative (-$0.42). Therefore live interactive mobile/desktop acceptance remains outstanding; no retry was made.
- No repository code or source datasets changed in this verification batch. This file is the only intended change in the present batch.
- Remaining product gaps against the full request: the browser suite provides strong synthetic privacy, duplicate-name, historical-name, false-positive and source-failure coverage, but does not yet demonstrate every requested distinct scenario (joint holders, old-address disambiguation, physical folio, issuer-held unpaid dividend, IEPF-transferred shares, demat handoff and deceased-holder/legal-heir route) as separate end-to-end fixtures. The Finder intentionally does not query private personal records.
- Current priority remains Individual Wealth Finder only. All unrelated open PRs remain untouched; do not resume them before all acceptance gates are satisfied.
- Next action: fund the connected browser wallet to enable live interactive click-through and responsive verification; then add/execute the missing distinct synthetic category scenarios, rerun the complete suite on the refreshed main SHA, and publish a reconciled acceptance report with actual coverage denominators. Do not label the project fully accepted yet.


## Individual Wealth Finder release-gate checkpoint — 2026-12-20 23:06 Asia/Kolkata

- Refreshed main before this handoff update; preceding main SHA: `57f94d91fb4b2011e0fc9fca4aa2d9c97999a6ed`.
- Latest code/test fix commit: `e8af20fa5268e6554bda3fb9863cbf1c45a76077` — corrected case-normalized privacy assertion in `tools/test_individual_wealth_finder_live.py`.
- Pages build/deploy: run 50657525321, success for exact SHA `e8af20fa5268e6554bda3fb9863cbf1c45a76077`.
- Live Playwright acceptance: run 50657527846, success for exact SHA. Verified click-through from Forgotten Shareholders, 390px mobile and 1366px desktop, official links, Hindi/Marwari presence, synthetic clue privacy, no URL/storage/cookie/network leakage, clear/reset.
- Site checks: run 50657527886, success for exact SHA. Compile, HTML/local links, sitemap, mobile/tablet shareholder pages, Finder privacy/failure-state tests all passed.
- Push workflow 50657526493 and GitLab mirror 50657527803: success.
- Open PRs at audit: 14. Left untouched; unrelated work remains paused.
- Added release-gate report: `data/forgotten-shareholders/individual-wealth-finder-release-gate-2026-12-20.md`, commit `57f94d91fb4b2011e0fc9fca4aa2d9c97999a6ed`.
- Acceptance: NOT ACCEPTED. Live UI/CI gates now pass, but product criteria remain partial: no verified nationwide issuer coverage denominator/freshness ledger, not all distinct requested synthetic category scenarios have end-to-end fixtures, complete primary-evidence security/successor coverage is not demonstrated, and the privacy/accessibility review is not exhaustive. The current tool intentionally does not access private investor-level records.
- Next action: source-coverage ledger and missing synthetic fixtures, then full test and live deployment acceptance against the refreshed final SHA. No unrelated VARTA work before acceptance.


## 23-Dec-2026 — Owner instruction and additional source-audit batch

**Pre-handoff main SHA:** `868b37608e60c6af0f0c3705800ae6c6a8ff930a`.

The project owner instructed that independent review be left for the time being and that all other work continue. The hourly automation prompt now explicitly says not to repeatedly ask for/arrange a reviewer and to keep that gate outstanding until the owner reopens it. No independent sign-off is claimed.

### Committed research and product corrections

- Corrected the public Forgotten Shareholders page's stale register counts to 8 corporate-action records, 46 issuer-level dividend-disclosure records and 12 name/successor event records. The page states that these are record counts, not unique issuers/investors or proof of entitlement.
- Added Arrow Securities and AVR Securities primary SEBI ISIN observations as SEC-0121 and SEC-0122. Both ISINs appear ACTIVE in the SEBI directory, but exchange listing/trading status and CIN continuity remain unresolved.
- Added a source-triage note for seven historic issuers covering 35 issuer-year workqueue rows. Updated the 35 rows' source-triage dates and note pointers; did not mark annual reports reviewed.
- Added the MCA VPD/GCC public-document search as the required next retrieval route for original issuer-specific IEPF-2/IEPF-4 forms. Updated all 164 filing-index rows with CIN-based VPD search instructions. No original filing receipt was newly verified.
- Added a dedicated MCA VPD retrieval note and refreshed the final acceptance report.
- The live VPD browser task could not start because the connected browser-research wallet was below zero. No login, payment or investor-wise attachment access was attempted.

### Exact-main technical queue at the pre-handoff SHA

- Site checks run 51334944881: queued.
- Finder live acceptance run 51334944673: queued.
- Pages deployment run 51334943192: queued.
- GitLab mirror run 51334944750: pending.

These runs target the pre-handoff SHA only. Fresh exact-main runs are required for this handoff/report commit; queued/pending is not success.

### Next actions

1. Check the exact-main site checks, Pages deployment and Finder live acceptance; diagnose failures rather than treating queue state as a pass.
2. Continue FY-by-FY annual-report retrieval, starting with the newly triaged seven issuers; retrieve and review actual documents or record source-specific access blockers.
3. Use MCA V3 VPD/GCC by verified CIN to locate original IEPF-2/IEPF-4 forms; record form title, filing date and SRN, and never copy investor-wise attachments.
4. Continue certified MCA name/CIN and NSDL/CDSL/SEBI/BSE/NSE security-lifecycle reconciliation; preserve unresolved conflicts.
5. Retry reader-inaccessible source documents through issuer/exchange/MCA alternate official routes.
6. Keep the independent-review gate outstanding and deferred. Do not transition to the Investor Recovery Workspace until all remaining Finder gates and explicit user acceptance are satisfied.

**Acceptance remains withheld.** The Finder is still limited to public issuer-evidence discovery and official personal-verification guidance, not nationwide personal-investor discovery.


## 23-Dec-2026 — second primary lineage batch

**Main SHA before this batch commit:** `67f08d8adf7de12117de2ce07844256b27be4617`.

### New evidence committed

- VFS-0013: issuer-published Sadhna Broadcast policy and 2015 EGM notice support the former-name chain Chirau Finance Investment and Leasing Company Limited → Chirau Broadcast Network Limited → Sadhna Broadcast Limited, CIN L92100DL1994PLC059093. ROC effective date still missing.
- VFS-0014: added SEBI ISIN INE049101012, ACTIVE in the directory, to the existing CILSON CIN/CSE evidence. ACTIVE does not prove exchange trading.
- VFS-0019: added MCA CIN L67120GJ1994PLC021494, SEBI ISIN INE544701019 (ACTIVE), and CSE scrip 015029 (CSE database says Under Liquidation). The CSE label is not a legal winding-up order.
- VFS-0020: NSDL May-2020 records Esskay Telecom ISIN INE913C01012 as Listed/Active; RBI 2024 records “Esskay Telecom Ltd (Name as per MCA - ETL Infrastructure Finance Limited)” with CIN U32204WB1993PLC060443. Effective ROC date and CIN/ISIN continuity remain open.
- Added security-history records SEC-0123 through SEC-0129 and name/successor events NAME-0013 and NAME-0014.
- Updated 20 issuer-year rows with dated source-triage notes. No annual-report status was changed; actual FY reports were not reviewed.

### Remaining work

1. Retrieve certified ROC name/CIN history for Sadhna/Chirau and Esskay/ETL.
2. Retrieve operative CSE delisting and court/NCLT liquidation/winding-up orders for EFCON/CILSON.
3. Verify NSDL/CDSL ISIN lifecycle and current RTA status for the affected issuers.
4. Continue annual-report review and original IEPF-2/IEPF-4 receipt retrieval through MCA V3 VPD/GCC by verified CIN.
5. Recheck exact-main workflows and live desktop/mobile acceptance; do not treat queued/pending runs as green.
6. Keep independent review deferred and outstanding as requested by the project owner.

**Acceptance remains withheld.**


### Security-history identifier integrity correction

A post-commit uniqueness check found that the newly appended issuer observations reused IDs already held by other 2026 records. Corrected the new observations to SEC-0121 through SEC-0129 while preserving all earlier record IDs. Re-parsed the file: 129 rows, 129 unique record IDs, zero duplicate composite keys and zero blank source URLs. The final acceptance report now records this correction.


## 23-Dec-2026 — corporate-action source recovery batch

**Main SHA before this batch:** `b815d4e3357e28792d5925f262adb01e137601b9`.

### Evidence improvements

- Vesuvius India: closed the old/new ISIN gap with BSE/NSE, CDSL and NSDL evidence. Old INE386A01015 → new INE386A01023, record date 10-Jun-2025, 10:1 split; aggregate depository debit/credit confirmed 11-Jun-2025. Added SEC-0130–SEC-0132.
- India Glycols: closed the old/new ISIN gap with postal-ballot approval, record-date notice, NSE circular and NSDL/CDSL execution. Old INE560A01015 → new INE560A01023, record date 12-Aug-2025, 2:1 split; aggregate execution confirmed 13-Aug-2025. Added SEC-0133–SEC-0135.
- IFSL: opened official Letter of Offer and FY2024-25 annual report; rights issue ratio, record date and aggregate allotment verified.
- JMA: readable NSE 11-Dec-2026 filing includes the joint physical/demat extinguishment certificate and CDSL confirmation. Aggregate 2,100 physical plus 12,57,654 demat shares extinguished. Holder-specific certificate details were not copied.
- Radico: issuer MOA/AOA opened; BIFR 30-Dec-2002 and ROC 20-Feb-2003 reverse-merger/name-change chronology confirmed.
- Charms: issuer scheme page and FY2023-24 annual report found; final NCLT order and record-date PDF still need alternate retrieval.

### Next actions

1. Continue alternate primary-source retrieval for Charms NCLT order/record-date documents and remaining blocked corporate-action links.
2. Continue original issuer-specific IEPF-2/IEPF-4 receipt retrieval through MCA V3 VPD/GCC by verified CIN.
3. Continue FY-by-FY annual-report review; do not upgrade annual-report status from corporate-action notices alone.
4. Recheck latest exact-main site checks, Pages deployment and live Finder acceptance; queued/pending is not success.
5. Keep independent review deferred and outstanding as requested.

**Acceptance remains withheld.**


## 23-Dec-2026 — Charms capital-reduction status update

SEBI's Nov-2026 Draft Letter of Offer is now used as a readable primary regulator source for Charms Industries' capital reduction. It confirms the NCLT order (26-Mar-2026), ROC registration (21-Apr-2026), record date (20-May-2026), BSE listing approval (14-Aug-2026), old suspended ISIN INE442C01012, new ISIN INE442C01020 and temporary ISIN IN8442C01029. Importantly, the DLoF states that as of its date the depository credit corporate action and BSE trading approval were still pending. Added SEC-0136–SEC-0139 and updated CAH-0004. The original NCLT PDF remains unreadable, and the current post-Nov-2026 depository status still needs confirmation.
