---
name: gateway-deployment
description: Deploy or audit local AI gateways and bounded request scheduling for multiple clients sharing limited GPU, RAM or CPU. Use for LiteLLM, 9Router, queues, 429/503, resource admission, or gateway routing.
---
# Gateway deployment

Read AGENTS.md, docs/workflows/Multi-Client-Scheduling.md and the requested gateway page (LiteLLM-Gateway.md or 9Router-Gateway.md). Use Context7 resolve_library_id then query_docs for the selected upstream and verify matching release, official docs and security advisories; do not transmit private logs or credentials. Inspect actual backend, model, memory and listening addresses. Choose one queue owner, estimate per-pool fit, and prefer one runtime and one gateway. Read configs/gateways/README.md for templates. Propose scoped installation, local-only endpoint, authentication, backups, bounded retries and rollback. Obtain authorization before execution. Validate using docs/reference/Gateway-Validation.md; verify actual waiting versus rejection, full-stream reservation, cancellation, memory and no external fallback. Report untested behavior as NOT RUN. Never install both gateways by default or claim rate limiting equals a global GPU scheduler.
