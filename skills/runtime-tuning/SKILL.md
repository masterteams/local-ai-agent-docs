---
name: runtime-tuning
description: "Diagnose and tune a local inference runtime with version-specific documentation and measured baseline. Use for slow generation, OOM, GPU placement, context or configuration changes."
---
# runtime-tuning

Read AGENTS.md, docs/workflows/Environment-and-Tuning.md, docs/reference/Upstream-Sources.md and the relevant runtime page. Inspect sanitized logs, baseline and actual allocations. Propose one reversible change with gates and rollback; execute only if authorized. Report measured deltas and failed tests. Do not bypass security.
