# Public exposure cleanup record

**Prepared:** 2 January 2027  
**Scope:** Remove VARTA confidential research and internal operating material from the public working tree.

## Private preservation

The material below was copied into the owner-controlled private repository before this public cleanup was prepared.

- Private repository: `ashubagri/VARTA-Private-Research` (visibility verified as private).
- Private snapshot of the research directory: source commit `d574d6d9daacab02667f3105a0bfb9153bc42ac0`.
- Initial research snapshot: 234 source files, 234 exact blob matches, zero missing paths or blob mismatches.
- Additional preserved material includes internal planning, research automation workflows, case-intelligence code and tests, issuer-import tooling, and the private research database schema.
- Private migration register and screening report are maintained in the private repository.

## Public working-tree removals in this proposal

This branch removes 266 files from the public working tree:

- 233 files under `data/forgotten-shareholders/`.
- Internal security review, monetisation checklist, growth and integration planning documents.
- Research automation workflows that access private data/API credentials.
- Internal case-intelligence, issuer-research and data-import scripts and their associated tests/fixtures.
- The private research database schema.

The public README was updated to remove the link to internal growth planning and to describe the shareholder service at a high level.

## What this PR does not do

- It does not merge or deploy.
- It does not alter branch protection or repository settings.
- It does not rewrite Git history.
- It does not remove content from existing forks, clones, cached pages, raw blob URLs, or third-party archives.
- It does not claim that prior exposure has been fully remediated.

## Historical exposure remediation

Deleting files in this PR only removes them from the proposed current tree. Earlier commits can still contain the same content. A separate coordinated history rewrite (for example, a `git filter-repo` rewrite followed by a force-with-lease update) would be required to remove those historical blobs from the repository's reachable history. That operation is destructive and can disrupt open PRs, forks and clones.

No history rewrite is included in this PR. Preserve the private repository snapshot and the original source commit as the audit record before any future rewrite. Recheck repository forks, clones, GitHub caches and any external mirrors as part of a separate exposure-response plan.

## Validation required before merge

- Run exact-head site checks and browser tests.
- Confirm public pages do not request deleted data files.
- Confirm sitemap and local links remain valid.
- Confirm no remaining internal-only files or references are shipped in the public tree.
- Review open PRs that still contain the removed files before merging this cleanup PR.
