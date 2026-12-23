# VARTA Research Dependency Review

**Review date:** 2026-12-23  
**Scope:** The two direct runtime dependencies currently imported by the research prototype: pandas and pypdf.  
**Decision:** Direct version ranges narrowed; dependency installation and dependency-backed CI remain **BLOCKED** until the environment-specific transitive lock, artifact hashes, complete advisory scan and licence/provenance record are independently verified.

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

## 3. Transitive dependency candidates

For a CPython 3.14 Linux x86-64 CI target, the expected required pandas runtime dependencies are:

| Package | Candidate | Licence / provenance notes |
|---|---:|---|
| numpy | 2.5.5 | PyPI SPDX expression: BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0; release files report provenance. |
| python-dateutil | 4.0.0 | PSF licence; release files report provenance. Version 4.0.0 requires Python >=3.11 and removed the six dependency. |

Pandas documentation identifies NumPy and python-dateutil as required dependencies; tzdata is only required for Windows and Pyodide/Emscripten. pypdf's typing-extensions dependency must be checked against the exact selected Python marker and resolver output rather than guessed.

Sources:
- https://pypi.org/project/numpy/2.5.5/
- https://numpy.org/news/
- https://pypi.org/project/python-dateutil/4.0.0/
- https://dateutil.readthedocs.io/en/stable/changelog.html
- https://pypi.org/project/typing-extensions/

These are candidate versions, **not** a completed lock. The complete resolver output must include every conditional/transitive package actually selected for the exact interpreter, OS, architecture and wheel policy.

## 4. pypdf security advisory findings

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

## 6. Required lock and CI gate

Before enabling dependency installation, complete all of the following:

1. Freeze the CI target: exact CPython patch, runner image, OS, architecture and supported wheel tags.
2. Resolve the full dependency graph in a clean isolated builder. Record all direct and transitive packages, exact versions, environment markers and package URLs.
3. Generate SHA-256 hashes for every permitted wheel; prefer binary wheels only. Do not build source distributions in CI.
4. Verify PyPI provenance attestations for selected artifacts where available and preserve upstream licence notices.
5. Run a complete current OSV/GitHub advisory scan against the resolved graph; record scan timestamp, database/source and exceptions. Re-run on every dependency update.
6. Verify licences for every transitive package and any bundled native libraries.
7. Add a separate dependency-backed CI job with no secrets, read-only repository permissions, no persisted checkout credentials, no external data access and a short timeout.
8. Add hostile PDF regression cases with strict file-size, page-count, memory and wall-clock limits in an isolated process. The current extractor has no such resource boundary yet, so do not expose it to arbitrary public uploads.
9. Keep the existing standard-library-only job independent, so dependency failure cannot suppress safety-contract tests.

The lock must be reviewed against the exact platform before it is committed. A direct pin or a green standard-library-only job is not a substitute for this gate.

## 7. Current disposition

- Direct candidate pins: **recorded**.
- Transitive graph: **not resolved**.
- Complete artifact hashes: **not generated/verified**.
- Full current advisory scan for every transitive dependency: **not completed**.
- Complete transitive licence inventory: **not completed**.
- Dependency-backed test job: **blocked**.
- pypdf hostile-input resource limits and isolated execution: **open**.
- No packages were installed or executed as part of this review.
