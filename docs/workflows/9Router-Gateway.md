# 9Router gateway deployment

## Purpose and evidence
9Router (decolua/9router) is a dashboard-oriented API router. Use for approved local/custom providers, aliases, client endpoint configuration, and optionally format translation. It does not establish a verified global VRAM queue. Do not use cloud fallbacks, subscription workarounds or credential sharing. Use [multi-client scheduling](Multi-Client-Scheduling.md) for resource control.

Context7 ID: /decolua/9router (resolved December 30, 2026). References: [upstream README](https://github.com/decolua/9router), [installation](https://github.com/decolua/9router/blob/master/gitbook/content/en/getting-started/installation.md), [CLI](https://github.com/decolua/9router/blob/master/cli/README.md), [environment](https://github.com/decolua/9router/blob/master/.env.example), [integration](https://github.com/decolua/9router/blob/master/gitbook/content/en/integration/other-tools.md), [troubleshooting](https://github.com/decolua/9router/blob/master/gitbook/content/en/troubleshooting.md), [releases](https://github.com/decolua/9router/releases), [security advisories](https://github.com/decolua/9router/security/advisories). Docs and CLI can diverge; verify selected release and actual help. No install was performed.

## Preparation and native installation
Inspect node -v and npm -v, package metadata, release notes/advisories and platform support. Context7 installation docs specify Node.js >=20 and npm >=9; use a currently supported, compatible Node release and inspect package engines. Choose approved pinned package version and official source. Avoid administrative install if user-scoped npm prefix is available; do not bypass OS policy.

```bash
npm view 9router version engines repository
npm install -g 9router@APPROVED_VERSION
9router --version
9router --help
```

Replace APPROVED_VERSION before running. Back up existing data and client configs if upgrading. Supply private random JWT_SECRET, INITIAL_PASSWORD, API_KEY_SECRET, MACHINE_ID_SALT, REQUIRE_API_KEY=true, ENABLE_REQUEST_LOGS=false in the environment before first launch, using [example env](../../configs/gateways/9router.env.example) as a field list, not a shell script with working credentials. Use OS-approved environment or secret store. Confirm the installed CLI supports flags:

```bash
9router --host 127.0.0.1 --port 20128 --skip-update --no-browser
```

Context7's CLI source shows default host 0.0.0.0, so explicit loopback matters. --skip-update helps preserve pinned version when supported. Open http://127.0.0.1:20128 in a browser. Set strong dashboard password immediately (INITIAL_PASSWORD applies to first initialization only, not existing password hash); verify dashboard and API auth before any client use. Do not rely on upstream default password. Verify listener is loopback.

## Docker alternative
Official current README documents published images decolua/9router and ghcr.io/decolua/9router (linux/amd64 and linux/arm64). Confirm chosen official tag/digest and architecture. Example native Docker shell:

```bash
docker run --name local-9router \
  --env-file /private/path/9router.env \
  -v 9router-data:/app/data \
  -p 127.0.0.1:20128:20128 \
  ghcr.io/decolua/9router:APPROVED_TAG
```

Use env DATA_DIR=/app/data, PORT=20128 and HOSTNAME=0.0.0.0 inside container; loopback-only host port mapping is the external boundary. Use a dedicated network, no privileged mode or Docker socket. A container cannot reach a host's loopback via its own 127.0.0.1; solve via verified restricted service network or prefer native launch, as described in [LiteLLM guide](LiteLLM-Gateway.md). Do not expose local inference to the LAN to work around networking. Source build is optional, use official checked-out release and its Dockerfile/lockfile rather than inventing a build procedure; docs have changed paths/ports.

## Connect local providers through dashboard
1. In Providers/Custom Providers (names vary by version) create a custom OpenAI-compatible Chat Completions provider. Select an explicit local base URL ending in /v1, not full /chat/completions path unless version specifically requires it. Examples for native same-host: Ollama http://127.0.0.1:11434/v1; LM Studio http://127.0.0.1:1234/v1; llama.cpp http://127.0.0.1:8080/v1; LiteLLM http://127.0.0.1:4000/v1. Use actual inspected listener and no external default. For container use reachable private service address.
2. Add a connection to that provider using exact upstream model ID and required key. For an intentionally unauthenticated local endpoint, use a nonsecret placeholder only if UI requires a value; for LiteLLM prefer scoped key where available. Do not enter real remote credentials into local unauthenticated endpoints.
3. Test direct backend, then provider test/model discovery. If model list lacks custom model, inspect selected release, provider discovery/manual model registration and known issues. Do not invent a model prefix: read the actual GET /v1/models response; select the exact exposed ID.
4. Create dashboard API key in Settings/API Keys, ensure REQUIRE_API_KEY=true and confirm unauthenticated access is rejected. Connect one client at http://127.0.0.1:20128/v1 with the generated key and actual model ID. Restrict scopes/models if supported. API compatibility is not identical to all OpenAI or Anthropic features.
5. Prefer a single local model alias. If using Combos/fallbacks, use only approved local endpoints and explicitly test selection/order/error behavior. Do not configure fallback to the same constrained GPU as a workaround for queue saturation. For chaining with LiteLLM, use one direction, one authoritative backend, no cycle or duplicated credentials.
6. Leave optional token compression, prompt rewriting, cloud sync, remote integrations and request logging disabled initially. Measure token reductions and regression-test exact code, JSON, RAG, tool calls and safety after any opt-in change. Local hosting alone does not prove no telemetry or network egress; inspect actual traffic and use approved restrictions. Do not enable automatic client config rewriting without backup and permission.

## Scheduling and resource limits
The reviewed official docs do not establish a global GPU FIFO/admission contract. Route all clients through one backend with verified queue; use [shared scheduler design](Multi-Client-Scheduling.md) for multiple backends. Provider rate limiting, cooldown, fallback or token compression is not device memory control. Use bounded client retries, appropriate deadlines and verify streaming completion. Treat any version-specific concurrency feature as unverified until tested.

## Persistence, diagnostics, rollback
Current README documents state at DATA_DIR/db/data.sqlite and backups at DATA_DIR/db/backups, default native data under ~/.9router (Windows storage may differ). Protect database and backups; they may contain provider credentials, API keys/settings and history. Stop writer or use documented consistent SQLite backup before upgrades; do not copy only the main SQLite file from an active WAL database. Keep signing secrets consistent, store separately, no Git. For Docker named volume backup use approved consistent backup procedure. Inspect docker logs or supported CLI --log only when needed; redact prompts and secrets.

Test [gateway acceptance](../reference/Gateway-Validation.md) including authentication, exact alias, two concurrent streams, overload, cancellation and no external forwarding. For 401/403 check gateway and upstream credentials separately; 404 verify base path/model ID; 429/503 inspect backend queue and combo/cooldown policy; model discovery failure verify direct /v1/models and version. Verify no duplicate native and Docker processes. If startup fails restore saved config and prior approved release. Undo client changes, stop only this instance, then optionally npm uninstall -g 9router or docker stop local-9router and docker rm local-9router after authorization; never delete persistent volume/state implicitly. Check [upstream troubleshooting](https://github.com/decolua/9router/blob/master/gitbook/content/en/troubleshooting.md).
