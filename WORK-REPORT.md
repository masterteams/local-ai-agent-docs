# Work report — December 30, 2026

## Scope and decisions
Audited the existing 15-file repository at initial commit b07bcacec80856a144a64f65b693f8d33b749713. Fourteen authored pages contained Persian; the article archive was English. Replaced all authored pages with English, preserved the archive unchanged, added hardware-neutral equations/backends, current upstream routes, debugging, integrations, security, skills, RAG manifest and offline estimator. Chose relative Markdown links for portability, compact route-first retrieval rather than duplicating the archive, and a standard-library calculator rather than installing dependencies. Historical settings remain distinct from general procedures.

## Validation and evidence limits
- Repository inventory and inspection: PASS for authored pages; archive content previously supplied in full and remote archive metadata inspected.
- Upstream research: performed for named primary sources in Source-Assessment; not every linked candidate resource was individually verified or pinned.
- English and relative-link static checks: see publication validation; archive intentionally unchanged (contains historical Obsidian author link and original external assets).
- Runtime/GPU tests, actual benchmark replication, RAG embedding/retrieval, Obsidian rendering, live skill/MCP integration: NOT RUN.
- Calculator self-test included; actual Python execution status must be reported separately, not assumed.
- Source limitations: no full second-test script/raw dataset, missing two exact evaluation fixtures, no independent hardware replication. Historical archive is the source for details not needed in normal agent retrieval.

No local runtime installation, security change or model download was performed. Repository remains a documentation and planning tool, not a validated universal configuration. Review compatibility at actual installed versions before any operational use. [Index](docs/INDEX.md).

## Gateway extension — December 30, 2026
Added hardware-neutral multi-client scheduling, separate LiteLLM and 9Router installation/configuration workflows, six example config/env files, gateway acceptance plan, fifth skill and RAG routes. Context7 resolved /websites/litellm_ai and /decolua/9router; three documentation queries returned current provider/setup/queue details. Cross-checked official web sources. Corrected the assumption that LiteLLM concurrency caps always wait: current documented ordinary saturation rejects with 429; dynamic_queue (>=1.111.0) is optional, per-deployment, Redis-dependent and non-streaming only. Chose runtime-owned waiting as the minimal baseline, no default cloud fallback, no hardcoded release without operator security review. The cross-runtime scheduler is a contract, not executable software. No installs, model downloads, client edits or real gateway/GPU tests performed. YAML examples are templates, not runtime-validated configurations. Static relative paths, manifest IDs and fence balance checked before commit. Live auth, streaming, queue saturation, memory, RAG and rollback tests remain NOT RUN. See [gateway acceptance](docs/reference/Gateway-Validation.md).
