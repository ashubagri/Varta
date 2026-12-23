# VARTA Research Dependency Review

**Review date:** 2026-12-23  
**Scope:** The two direct runtime dependencies currently imported by the research prototype: pandas and pypdf.  
**Decision:** A platform-specific five-package hash lock has been created and validated for CPython 3.14.4 / Linux glibc x86-64. The separate, read-only, hash-enforced dependency-backed CI job passed on 2026-12-23 (20 dependency-backed tests; pip check clean). This is not a general-purpose or production dependency approval; PDF hostile-input isolation and full ongoing advisory automation remain separate gates.

## 1. Existing dependency risk

The previous declarations were:

- \`pandas>=2.2,<4\`
- \`pypdf>=5,<7\`

These ranges allowed old transitive dependencies and, critically, excluded pypdf 7.x security fixes while permitting vulnerable 5.x/6.x releases. The requirements file now records direct candidate pins only:

- \`pandas==3.1.2\`
- \`pypdf==7.4.2\`

The file explicitly says it is **not** a lockfile and must not be installed until a complete hash-locked environment is produced.

## 2. Direct dependency review

| Package | Candidate | Licence / provenance | Review notes |
|---|---:|---|---|
| pandas | 3.1.2 | BSD-3-Clause; PyPI release reports Trusted Publishing provenance for release files | Stable patch release; requires Python >=3.11. Required runtime dependencies include NumPy >=2.0.2 and python-dateutil >=2.9.0. |
| pypdf | 7.4.2 | BSD-3-Clause; PyPI reports provenance for release artifacts | Pure-Python PDF parser. 7.4.2 is the patch release for the 17-Dec-2026 ASCII85Decode memory-exhaustion advisory. |

Sources:
- https://pypi.org/project/pandas/3.1.2/
- https://pandas.pydata.org/docs/getting_started/install/
- https://pypi.org/project/pypdf/7.4.2/
- https://github.com/py-pdf/pypdf/security/advisories

## 3. Exact platform lock and transitive dependency review

For the observed CPython 3.14.4 / Linux glibc x86-64 CI target, the locked graph is:

| Package | Candidate | Licence / provenance notes |
|---|---:|---|
| numpy | 2.5.5 | PyPI SPDX expression: BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0; release files report provenance. |
| python-dateutil | 4.0.0 | BSD-3-Clause SPDX expression (upstream notes dual licensing for later contributions); PyPI release files report provenance. Version 4.0.0 requires Python >=3.11, removes the six dependency and declares tzdata as a dependency. |
| tzdata | 2026.6 | Apache-2.0; PyPI release wheel reports Trusted Publishing provenance. Required by python-dateutil 4.0.0. |

Pandas 3.1.2 requires NumPy >=2.3.3 on Python 3.14 (the general >=2.0.2 floor applies to older supported Python versions) and python-dateutil >=2.9.0. Although pandas itself only adds tzdata on Windows/Emscripten, python-dateutil 4.0.0 declares tzdata as a runtime dependency on this target. pypdf 7.4.2 declares typing-extensions only when Python is below 3.11; that marker is false for Python 3.14.4. The resulting five-package lock is `tools/varta_research/requirements-ci-py314-linux-x86_64.lock`.

Sources:
- https://pypi.org/project/numpy/2.5.5/
- https://numpy.org/news/
- https://pypi.org/project/python-dateutil/4.0.0/
- https://dateutil.readthedocs.io/en/stable/changelog.html
- https://pypi.org/project/typing-extensions/

All five packages are exact pins and the lock contains one SHA-256 for the exact permitted wheel for this target:

| Wheel | SHA-256 |
|---|---|
| `numpy-2.5.5-cp314-cp314-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | `c48960d420e90cf305cb1fde0d4e6082cc90512cda87a9acf0b6e04e91cf4abe` |
| `pandas-3.1.2-cp314-cp314-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl` | `e197a15ffe7a712afedbbf28cd3d4149bbf1f08a2bfad48c86141fcf22ec5d01` |
| `pypdf-7.4.2-py3-none-any.whl` | `50c057d2928b337757944aff50d9da4f72666381f9f94f3684f490f1380bd3f7` |
| `python_dateutil-4.0.0-py3-none-any.whl` | `a5e246f79eb80475e691bf93862cead98decd8a498cf53ba0516fcdc0f50dc1c` |
| `tzdata-2026.6-py2.py3-none-any.whl` | `0a10eec6e13ef16b627fabed9a5f2ba61a62b1c67f327305f4e7e412a70b4aec` |

`pip --require-hashes --no-deps --only-binary=:all:` is required: dependencies are enumerated explicitly, source distributions are forbidden, and the Python/OS/architecture guard must run before installation. This lock is not valid for other Python versions, OSes, architectures or runner images.

## 4. Advisory snapshot and pypdf security findings

An OSV search snapshot was reviewed on 2026-12-23 for the exact package names in the locked graph. NumPy search results included historical upstream advisories fixed before 2.5.5; the pandas search surfaced similarly named malicious packages, not the canonical pandas package. The python-dateutil search surfaced malicious lookalike packages (including `python-dateutil2`), not the canonical `python-dateutil` distribution. No direct tzdata advisory was returned by the reviewed search. These are search results at a point in time, not a guarantee of absence; repeat a package-version-aware OSV scan on every lock refresh.

Search references: https://osv.dev/list?ecosystem=PyPI&q=numpy ; https://osv.dev/list?ecosystem=PyPI&q=pandas ; https://osv.dev/list?ecosystem=PyPI&q=python-dateutil ; https://osv.dev/list?ecosystem=PyPI&q=tzdata


The upstream advisory feed showed multiple 2026 parser resource-exhaustion issues. Relevant examples:

| Advisory | Impact | Upstream fixed version |
|---|---|---:|
| GHSA-fp3h-c4fm-7vvf / CVE-2026-102995 | Large memory use parsing large /ToUnicode streams | 6.18.1 |
| GHSA-jw7q-gvrg-4vj3 / CVE-2026-102997 | Long runtimes on malformed FlateDecode streams | 6.18.1 |
| GHSA-v247-6f48-mgcj / CVE-2026-102999 | Long runtimes when accessing embedded files | 6.19.0 |
| GHSA-w23x-9jrw-r45c / CVE-2026-103000 | Large memory use for page labels | 6.19.0 |
| GHSA-5chg-c4f3-fw2p | Large memory use for cross-reference streams | 7.1.1 |
| GHSA-7f8r-xhw3-553h | Large memory use for inline image fallback | 7.1.1 |
| GHSA-cqpq-3wwr-f5p2 | Large memory use for ASCIIHexDecode | 7.1.1 |
| GHSA-8228-3pmm-p2wh | Large memory use for embedded files | 7.2.0 |
| GHSA-q8xc-gmv4-62h9 | Large memory use for /Indexed colour lookup tables | 7.2.0 |
| GHSA-q6rc-4jr6-xr5p | Large memory use for CMaps | 7.3.1 |
| GHSA-qhwx-25gm-r8w7 | Large memory use for named destinations | 7.3.1 |
| GHSA-rv89-cpj4-746j | Large memory use for ASCII85Decode filter | 7.4.2 |

The direct candidate 7.4.2 includes the listed upstream fixes through the latest advisory reviewed on 23-Dec-2026. This is not a guarantee that no undisclosed or later vulnerability exists.

Sources:
- https://osv.dev/vulnerability/PYSEC-2026-4154
- https://osv.dev/vulnerability/PYSEC-2026-4159
- https://osv.dev/vulnerability/GHSA-cgf9-327m-v77c
- https://github.com/py-pdf/pypdf/security/advisories/GHSA-5chg-c4f3-fw2p
- https://github.com/py-pdf/pypdf/security/advisories/GHSA-7f8r-xhw3-553h
- https://github.com/py-pdf/pypdf/security/advisories/GHSA-cqpq-3wwr-f5p2
- https://github.com/py-pdf/pypdf/security/advisories/GHSA-8228-3pmm-p2wh
- https://github.com/py-pdf/pypdf/security/advisories/GHSA-q8xc-gmv4-62h9
- https://github.com/py-pdf/pypdf/security/advisories/GHSA-q6rc-4jr6-xr5p
- https://github.com/py-pdf/pypdf/security/advisories/GHSA-qhwx-25gm-r8w7
- https://github.com/py-pdf/pypdf/security/advisories/GHSA-rv89-cpj4-746j

## 5. pandas security boundary

The pandas project states that pickle-backed readers can execute arbitrary Python code and that pandas does not add a security boundary around pickle. It also states that eval/query expression execution is not secured by pandas. VARTA's current prototype must not use \`read_pickle\`, untrusted \`eval\`/ \`query\` expressions, or treat pandas as a sandbox. CSV ingestion remains the intended path for this research prototype.

Source: https://github.com/pandas-dev/pandas/security

## 6. Lock verification and remaining CI gate

Completed for the single research CI target:
1. Recorded CPython 3.14.4, Linux glibc x86-64 and the observed Ubuntu 26.04 hosted runner image. The job must assert these values and fail closed if they change.
2. Resolved the full runtime graph from the upstream project metadata: pandas -> NumPy + python-dateutil; python-dateutil -> tzdata; pypdf has no extra dependency on Python >=3.11. The exact five packages are in the lock.
3. Recorded SHA-256 hashes for all five exact compatible wheels in `requirements-ci-py314-linux-x86_64.lock`. Install only with `--require-hashes --no-deps --only-binary=:all:`; no source builds or resolver-selected transitive dependencies.
4. PyPI release pages report provenance attestations for the selected pandas, NumPy, pypdf, python-dateutil and tzdata wheel artifacts. The hashes in the lock are copied from those PyPI release pages; pip's `--require-hashes` accepted all five downloads in CI. This review did not independently run Sigstore verification.
5. Added a weekly, pull-request, research-push and manual OSV scan against the exact lock using Google OSV-Scanner v2.8.0 pinned by immutable OCI digest. Run 51392815833 scanned five packages and returned `No issues found`; the job fails on findings or scanner errors.
6. Recorded SPDX/licence data for all five packages; preserve notices and recheck on every update.

Still open:
- Independently verify PyPI Sigstore attestations and provenance identities for every exact wheel; the hashes are enforced by pip but the attestation signatures have not yet been verified independently.
- Maintain the weekly OSV scan and retain reviewable scan outputs/results; one clean run is only a point-in-time database match.
- PDF file/page/text caps and a Linux worker with CPU/address-space/file-size/open-file limits and parent timeout are implemented and tested. External container/seccomp/network isolation, non-root execution and adversarial corpus remain open; do not expose to arbitrary public uploads.
- Keep the standard-library-only job independent, so dependency failure cannot suppress safety-contract tests.

## 7. CI verification and current disposition

**Passing dependency-backed run:** [51390539875](https://github.com/ashubagri/Varta/actions/runs/51390539875), initial exact-lock validation. The later expanded run [51392414306](https://github.com/ashubagri/Varta/actions/runs/51392414306) passed 47 standard-library tests and 32 dependency-backed tests after PDF worker, WAP SVG, privacy and classifier test additions.

- Platform guard passed: CPython 3.14.4, Linux x86-64, glibc 2.43 on Ubuntu 26.04.
- Five exact wheels installed from PyPI under `--require-hashes --no-deps --only-binary=:all:`; no hash mismatch.
- Isolated virtual environment confirmed; `pip check` reported no broken requirements.
- Installed versions matched all five lock entries.
- Dependency-backed research suite at initial lock validation: **20 tests passed**.
- Standard-library-only safety suite at initial lock validation: **42 tests passed**.
- Expanded exact-branch run 51396272508: **33 dependency-backed tests and 69 standard-library tests passed** after adding all-39 register file auditing, integrated PDF evidence bundles and the OCR/Tesseract evaluation work.
- The first attempt correctly exposed contamination from runner-global packages; the job was changed to use a dedicated venv. The next attempt exposed a test fixture that failed to pass the invalid window cases into the function; the fixture was corrected. No moving-average calculation code change was needed. The passing run is after both corrections.


- Direct pins: **recorded**.
- Exact CPython 3.14.4 / Linux glibc x86-64 transitive graph: **locked to five packages**.
- SHA-256 wheel hashes: **recorded for the selected artifacts; pip hash enforcement required**.
- PyPI provenance: **reported by PyPI for the selected release artifacts; independent Sigstore verification remains open**.
- Licence inventory: **recorded for all five packages; notices must be preserved**.
- OSV: **automated weekly/PR/push scan active; run 51392815833 scanned five locked packages and reported no issues**.
- Dependency-backed CI: **passed in the isolated, hash-enforced job on the exact target; 33 tests in run 51396272508; not a production approval**.
- pypdf process/resource isolation: **prototype implemented and tested; external container/seccomp/network sandbox remains open**.
- No packages were installed locally. The first controlled CI installation and dependency-backed tests passed; the job remains locked to the single recorded platform.


## 8. Automated OSV advisory scanning

A separate workflow, `.github/workflows/osv-dependency-scan.yml`, now scans only the five-package exact-platform lock on research-branch pushes, lock changes, pull requests, manual dispatch and a weekly schedule.

- Scanner: Google OSV-Scanner v2.8.0, Apache-2.0.
- Upstream release commit: `5c1b03db0f3b2748c69987dccbe5b360ed0135f7`; the release is signed by GitHub's verified release key.
- Container: `ghcr.io/google/osv-scanner@sha256:ac5adadd5ad1bedcb2b09b68f7955084237754dbcc2cb77220fdb05d3d71cb7e`, pinned by immutable digest, not a mutable tag.
- The scanner's Dockerfile defines `/osv-scanner` as the CLI entrypoint. The image is read-only, drops Linux capabilities, sets no-new-privileges, limits PIDs/memory/CPU, mounts the repository read-only and uses a temporary filesystem.
- The scanner must reach OSV's vulnerability database/API; this job uses Docker bridge networking and therefore has outbound network access. It receives no secrets and the only mounted repository content is read-only. This is a narrowly scoped advisory job, not a general data-ingestion workflow.
- It scans only `requirements-ci-py314-linux-x86_64.lock` via the explicit requirements.txt parser override. It does not scan installed runner-global packages or infer that the lock applies to other platforms.
- Findings fail the job; a scanner execution failure also fails the job.

Upstream references:
- https://github.com/google/osv-scanner
- https://github.com/google/osv-scanner/releases/tag/v2.8.0
- https://github.com/google/osv-scanner/blob/5c1b03db0f3b2748c69987dccbe5b360ed0135f7/goreleaser.dockerfile
- https://github.com/google/osv-scanner/blob/5c1b03db0f3b2748c69987dccbe5b360ed0135f7/.goreleaser.yml
- https://google.github.io/osv-scanner/supported-languages-and-lockfiles/

First automated exact-lock scan [51392815833](https://github.com/ashubagri/Varta/actions/runs/51392815833) passed on 2026-12-23. The log confirms the scanner parsed exactly five packages from the lock and reported `No issues found`. This is a time-stamped database observation, not a guarantee against undisclosed vulnerabilities. The lock is re-scanned weekly and on every lock change.


## 9. CI-only PDF sandbox image review

The PDF worker test workflow uses the official Docker Library Python image:
- Image: `docker.io/library/python@sha256:8548aabd3961a19911cca28aabb3791b9301a018a99af27e5105b49db1b15b12`
- Platform: linux/amd64; Python 3.14.11; Debian Trixie slim.
- Official image listing: https://hub.docker.com/layers/library/python/3.14.11-slim/images/sha256-8548aabd3961a19911cca28aabb3791b9301a018a99af27e5105b49db1b15b12
- Official image Dockerfile source: https://github.com/docker-library/python/blob/9992a90f27bad0eb30bbcacb184aecd202fcb699/3.14/slim-trixie/Dockerfile
- Docker Library metadata repository: https://github.com/docker-library/official-images/blob/master/library/python
- Docker Library image metadata licence: MIT. Python itself is PSF-licensed; Debian packages retain their own package licences/notices.
- Python 3.14.11 source archive SHA-256 in the reviewed Dockerfile: `700b6544c39dab58dcde2d9358e77a3408995aa1bf9fa6eb51105432fe4e6335`.

The workflow downloads the exact five hash-locked binary wheels on the GitHub runner, then installs them offline inside the container. The PDF worker tests execute with `--network none`, a read-only root filesystem, read-only repository and wheelhouse mounts, all capabilities dropped, no-new-privileges, Docker's default seccomp profile, non-root runner UID, PID/memory/CPU/open-file limits and a noexec tmpfs. Run [51401235782](https://github.com/ashubagri/Varta/actions/runs/51401235782) passed all 12 PDF extraction/worker tests.

This is a CI-only sandbox for synthetic fixtures. The base image is pinned by immutable digest but is not separately scanned for OS package CVEs in this workflow; the OSV job scans the five Python lock packages only. Do not treat this as production authorisation or as permission to accept public uploads.
