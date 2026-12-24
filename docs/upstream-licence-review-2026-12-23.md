# VARTA Eight-Source Upstream Licence and Maintenance Review

**Review date:** 2026-12-23  
**Scope:** Upstream repositories selected as research starting points. No third-party source code, model weights, datasets or binaries were copied into VARTA.

## 1. Python and scientific computing

| Upstream | Observed licence | Use decision | Open checks |
|---|---|---|---|
| pandas | BSD-3-Clause | Dependency only through exact research CI lock | Recheck transitive notices and advisories at every lock refresh. |
| NumPy | BSD-3-Clause and additional notices for bundled components | Dependency only through exact research CI lock | Preserve complete notices; verify wheel provenance independently. |
| SciPy | BSD-3-Clause | Not installed or adopted | No VARTA use currently requires it; review transitive BLAS/LAPACK and binary provenance before any adoption. |
| Matplotlib | Project licence requires release-specific confirmation | Not installed or adopted | Verify exact release licence, fonts and transitive dependencies before adoption. |
| pypdf | BSD-3-Clause | Exact pinned research dependency | Hostile-input sandbox remains incomplete despite worker limits. |

## 2. OCR and model components

| Upstream | Observed licence / terms | Use decision | Open checks |
|---|---|---|---|
| Tesseract engine | Apache-2.0 | Assessed; not installed in VARTA CI | Pin exact release and distro build; inventory Leptonica and native libraries. |
| Tesseract tessdata / tessdata_best / tessdata_fast / langdata | Each repository LICENSE is Apache-2.0; tessdata README states its language data files are Apache-2.0 and based on tesseract-ocr/langdata | Assessed; no traineddata downloaded | Verify exact language file, version, model provenance and any upstream language-data changes before use. |
| Gemma implementation repository | Apache-2.0 code licence | Code licence alone does not authorise model weights | Obtain exact model-card and weight terms for the chosen version; no weights downloaded. |
| Gemma model weights | Version-specific Gemma terms/model card, not inferred from source repository licence | Not adopted | Legal/usage terms, acceptable use, redistribution, safety, model card, hardware and retention review required. |

Tesseract documentation explicitly distinguishes the OCR engine from the traineddata files. The language data are separately obtained and installed. The standard three-letter code mar is Marathi; it must not be described as Marwari. The VARTA synthetic OCR harness includes a Marwari-labelled evaluation bucket, but that does not establish a trained model or available language pack for Marwari.

References:
- https://github.com/tesseract-ocr/tesseract
- https://github.com/tesseract-ocr/tessdata
- https://github.com/tesseract-ocr/tessdata_best
- https://github.com/tesseract-ocr/tessdata_fast
- https://github.com/tesseract-ocr/langdata
- https://tesseract-ocr.github.io/tessdoc/Installation.html
- https://tesseract-ocr.github.io/tessdoc/Data-Files
- https://github.com/google-deepmind/gemma
- https://ai.google.dev/gemma/terms

## 3. Document conversion and privacy

| Upstream | Observed licence | Use decision | Open checks |
|---|---|---|---|
| Microsoft MarkItDown | MIT | Assessed only; not installed or invoked | Review full transitive graph, optional converters, parser attack surface, maintenance and sandbox requirements. |
| Presidio (Data Privacy Stack) | MIT | Assessed only; not installed or invoked | Review recognizers, NLP/model downloads, transitive graph, language support, false negatives/over-redaction and community governance. |

A permissive top-level licence does not approve the package's transitive dependencies or make document parsing safe. Both tools remain outside the research runtime.

References:
- https://github.com/microsoft/markitdown
- https://github.com/data-privacy-stack/presidio

## 4. Donne Martin learning/reference repositories

| Repository | Observed licence | Reuse decision |
|---|---|---|
| system-design-primer | README/LICENSE.txt states CC BY 4.0 | Concepts may inform independently written architecture. Attribution required if any specific text/diagram is reproduced; no assets copied. |
| data-science-ipython-notebooks | Repository says Donne Martin-created content is Apache-2.0; third-party content retains its own licence | No notebook or third-party asset copied. Every item must be checked individually before reuse. |
| interactive-coding-challenges | Apache-2.0 for repository-created code/resources | No code copied; independently authored VARTA contracts/tests only. |

References:
- https://github.com/donnemartin/system-design-primer
- https://github.com/donnemartin/data-science-ipython-notebooks
- https://github.com/donnemartin/interactive-coding-challenges

## 5. Agents SDK and evaluation

| Upstream | Observed licence / status | Use decision |
|---|---|---|
| OpenAI Agents SDK for Python | MIT repository licence | No SDK runtime or external API call adopted. |
| OpenAI hosted Evals API/dashboard | Retirement announced for 2026-11-30 | Do not build new VARTA workflows on the retired hosted Evals service. |
| Promptfoo | Candidate evaluation runner only | No install or integration until its exact release, transitive lock, licence, data handling and execution model are reviewed. |

References:
- https://github.com/openai/openai-agents-python
- https://developers.openai.com/api/docs/guides/agents/sdk
- https://www.promptfoo.dev/

## 6. Adoption gate

Before adopting any upstream package, model or dataset:
1. Pin exact release/commit and artifact digest/hash.
2. Verify the top-level and complete transitive licence inventory.
3. Review maintenance activity, security advisories and release provenance.
4. Review model card, weights, language data and dataset terms separately from code.
5. Review data retention, telemetry, network egress and subprocess behavior.
6. Add synthetic regression tests and a bounded isolated execution environment.
7. Document the VARTA-specific use, limitations, rollback and approval.

**Decision:** The current PR contains original VARTA-specific implementations and contracts only. These upstream projects remain references or bounded research dependencies; no new OCR, LLM, conversion or privacy runtime is adopted.
