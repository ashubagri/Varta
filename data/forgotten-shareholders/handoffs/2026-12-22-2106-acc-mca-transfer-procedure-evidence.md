# Individual Wealth Finder — ACC MCA ROC-transfer procedure evidence

Date: 2026-12-22 21:06 IST
Repository: https://github.com/ashubagri/Varta
Parent main SHA: `90bd218ae55740841c1d4309cbb9bf1b50021613`

## Work completed
- Re-fetched latest main, workflow runs, open PRs, current register audit and prior handoff.
- Exact latest prior main `13c18e50cf526e787d8b6f484302c0bdd15b14d0`: Finder live acceptance passed; Pages deployment passed; GitLab mirror passed; site checks failed.
- Diagnosed site-check failure from job log: 169 tests, one assertion mismatch. The ACC review note says `Exact ROC transfer certificate/effective date`; the stale test expected lower-case `exact ROC transfer certificate/effective date`.
- A concurrent main commit `3df9c6ba138acb59de1c3531ba6b31c0b6c5102f` already updated the assertion capitalization to match the note. Subsequent commit `a7660a467abd231893328d0a656b24f8e9f7c05a` was created with identical test content (no substantive code/test delta); do not count it as a functional fix.
- New source-backed improvement: ACC lineage CSV now records the official MCA FAQ describing required filings for an inter-State or inter-ROC registered-office shift: MGT-14, INC-23, GNL-1, INC-28 and INC-22. It explicitly says this is procedure only, not proof ACC filed the forms or the actual effective date.
- Official MCA source: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/company-services/incorporation/change-company-information.html
- ACC row retains old Maharashtra CIN `L26940MH1936PLC002515`, current Gujarat CIN `L26940GJ1936PLC149771`, and the need for certified ACC-specific transfer filings/order.

## Files changed
- `data/forgotten-shareholders/company-name-successor-events.csv`: added MCA procedural source title/URL and a strict note distinguishing legal procedure from issuer-specific proof.
- This handoff file.

## Commits
- Evidence update: `90bd218ae55740841c1d4309cbb9bf1b50021613`.
- This handoff commit follows it on main.

## Tests/deployments
- At SHA `13c18e50cf526e787d8b6f484302c0bdd15b14d0`: Finder live acceptance success, Pages deployment success, GitLab mirror success; site checks failed on the single case-sensitive assertion.
- At this handoff creation, fresh runs for newer SHAs are pending/queued. No passing post-update test or deployment is claimed.
- Exact latest-main verification is still required after this handoff commit.

## Register audit / blockers
- Provenance audit currently contains 11 individual register entries; 28 of 39 remain.
- Suven/Cohance specific CIN/ROC transfer proof remains outstanding.
- ACC specific MGT-14/INC-23/GNL-1/INC-28/INC-22 filings or certified MCA order/transfer certificate and effective date remain outstanding. MCA FAQ alone does not resolve it.
- Other old/current ISIN and exchange status/date gaps remain.
- Full 14-scenario guided UI, privacy, false-positive, security and accessibility gates need final exact-SHA evidence.
- Independent human reviewer sign-off remains an external hard gate; no independent review is claimed.
- Final acceptance report and explicit user acceptance remain outstanding.

Product boundary: public issuer-level evidence discovery plus official verification guidance, not exhaustive personal-investor discovery. Private clues remain local; company hits are leads, not proof of ownership or entitlement. No unrelated VARTA work was advanced.
