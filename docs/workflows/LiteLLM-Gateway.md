# LiteLLM gateway deployment

## When to use
Use LiteLLM when multiple local clients require a unified API, explicit versioned configuration, model routing, access policies or optional virtual keys. It is a gateway, not a GPU scheduler. Read [multi-client scheduling](Multi-Client-Scheduling.md) first. Use local-only routes unless external processing is separately authorized.

## Source and version gate
Context7 library: /websites/litellm_ai (official docs; resolved December 30, 2026). Primary references: [installation](https://docs.litellm.ai/docs/proxy/docker_quick_start), [configuration](https://docs.litellm.ai/docs/proxy/config_settings), [routing](https://docs.litellm.ai/docs/routing), [Ollama](https://docs.litellm.ai/docs/providers/ollama), [OpenAI-compatible providers](https://docs.litellm.ai/docs/providers/openai_compatible), [security advisories](https://github.com/BerriAI/litellm/security/advisories), [releases](https://github.com/BerriAI/litellm/releases). A reviewed release note was v1.116.0 (December 29, 2026); v1.108.36 LTS was also documented. These are research anchors, not a guarantee of latest safe release. Before installing, check official package/image provenance, current advisories, supported Python/OS/architecture, dependencies and choose a patched pinned release. Do not install an arbitrary historical version. No installation was executed for this repository update.

## Prerequisites and installation
Inventory the existing backend, model IDs, listener, authentication and memory. Ensure runtime-owned waiting is configured and works directly. Choose ONE deployment method; prefer native process if Docker overhead is material.

### Native isolated Python environment (Windows/Linux/macOS as supported)
After authorization, from a dedicated working directory:

```bash
python -m venv .venv
# POSIX shell:
. .venv/bin/activate
# Windows PowerShell instead: .\.venv\Scripts\Activate.ps1
python -m pip install "litellm[proxy]==APPROVED_VERSION"
python -m pip show litellm
litellm --help
```

Replace APPROVED_VERSION with verified version before execution. If PowerShell blocks activation, use the environment's python/executable directly; do not disable execution policy. Do not install globally or into unrelated environments. Check dependency health with python -m pip check. Record resolved dependency versions; pin approved updates and keep prior environment available.

### Local Docker alternative
Use official image registry and release tag/digest verified against upstream release notes. Current docs demonstrate docker.litellm.ai/berriai/litellm or ghcr.io/berriai/litellm; confirm supported tag rather than assuming a naming pattern. Example (POSIX shell, replace placeholder tag and provide secrets through approved environment):

```bash
docker run --name local-litellm \
  --env-file /private/path/litellm.env \
  -v "$PWD/litellm.yaml:/app/config.yaml:ro" \
  -p 127.0.0.1:4000:4000 \
  ghcr.io/berriai/litellm:APPROVED_TAG --config /app/config.yaml
```

Use Windows-appropriate absolute mount syntax if needed. Inside container loopback is the container itself; use a verified private backend service DNS name on a dedicated network or Docker Desktop host address if supported. Linux host-gateway mapping is conditional, and a host service bound only to 127.0.0.1 is not automatically reachable from bridge containers. Do not expose host inference to LAN to fix this; prefer native deployment or an explicitly restricted private interface/firewall. Do not mount the Docker socket or use privileged mode. Inspect logs and actual host listener.

## Configuration
Copy one template from [configuration examples](../../configs/gateways/README.md) to private litellm.yaml. Use an exact model ID already available. Ollama native provider uses ollama_chat/MODEL_ID and api_base http://127.0.0.1:11434 (no /v1); LM Studio, llama.cpp or another verified OpenAI-compatible upstream uses openai/MODEL_ID and its /v1 base. Configure any real upstream key in a secret store; a placeholder can satisfy client libraries only for an upstream that deliberately accepts unauthenticated local calls. Never use a real cloud credential for a local untrusted endpoint. Set a randomly generated LITELLM_MASTER_KEY starting with sk- in private environment; never commit or log it.

Default templates use a single alias, no fallback, num_retries=0 and router timeout=180 seconds as an illustrative budget; adjust after measuring. For runtime-owned waiting do NOT add a one-request reject cap at LiteLLM if clients are meant to wait in the backend. Set runtime queue limits instead; configure a shared bounded admission layer if required. Do not allow arbitrary models/URLs or request options that bypass limits. Keep context, output budget and model residency bounded at the actual runtime or trusted admission layer; a YAML default does not enforce a hard maximum against all clients.

```bash
litellm --config /private/path/litellm.yaml --host 127.0.0.1 --port 4000
```

Inspect current CLI flags (especially worker count); use one worker for simple local setup and verify actual process count. Check startup logs, then GET /v1/models and POST /v1/chat/completions using Bearer master key in a protected client. Base URL for OpenAI-compatible clients: http://127.0.0.1:4000/v1. Alias: local-chat. For trusted personal local use, master-key-only deployment may suffice but it is admin-level; do not distribute it to untrusted clients.

## Concurrency and genuine waiting: version-sensitive
Current [routing docs](https://docs.litellm.ai/docs/routing) describe max_parallel_requests under each deployment's litellm_params, default_max_parallel_requests under router_settings, and immediate 429 rejection on saturation; older versions could wait. general_settings.global_max_parallel_requests is documented as proxy-wide, not GPU-wide. Verify installed schema and worker coordination before relying on it. See [reject-only overlay](../../configs/gateways/litellm-reject-limit.example.yaml). It is an alternative policy, not FIFO. Keep retries disabled or explicitly bounded; caller overrides may exist and must be tested.

Since v1.111.0 upstream documents optional router_settings.dynamic_queue for async non-streaming chat completions, with router Redis, default_priority, explicit max_waiting 1–64 per deployment and queue_timeout. See [experimental overlay](../../configs/gateways/litellm-dynamic-queue.example.yaml). It reacts to provider congestion 429/529; it is not an unconditional device-wide semaphore, does not cover streaming or all endpoints, and coordination failure resumes ordinary routing. Full queue returns 503 and cumulative waiting timeout 408 in current docs. Lower priority numbers first, FIFO ties; no tenant reservation. Test behavior with installed version, retries, Redis failure and actual workload. Older experimental /queue/chat/completions is a separate API; do not assume compatibility or substitute it silently for streaming clients. For strict global waiting, follow the shared scheduler contract in [scheduling](Multi-Client-Scheduling.md).

## Advanced: per-client keys and observability
For database-backed virtual keys/budgets, use the [official virtual-key guide](https://docs.litellm.ai/docs/proxy/virtual_keys) and version-matched deployment/migration instructions. Install/configure private PostgreSQL only if needed. Set DATABASE_URL via secret storage, preserve backup, confirm migrations, use admin to generate scoped keys limited to approved local-chat model and per-client budgets/limits. Verify actual enforcement and reject unauthorized routes. No-db deployment does not provide equivalent virtual-key/budget persistence. Redis is optional for simple deployment; if used, keep it private/authenticated, isolate key namespace, measure RAM and verify failure behavior. Do not publish database or Redis ports. Do not enable external callbacks, arbitrary MCP/stdio execution, dynamic provider URLs, cloud fallback or logging of full prompts by default. Review [outbound traffic/offline mode](https://docs.litellm.ai/docs/proxy/outbound_requests) for current release; local provider routes alone do not prove no egress. Enforce approved network policy.

## Validation, debugging and lifecycle
Follow [acceptance plan](../reference/Gateway-Validation.md). A 401/403 means check credentials/model scope; 404 check alias and provider path; 429 distinguish intentional reject cap from backend congestion; 503 inspect queue/full/health; 408/504 check queue and client/proxy deadlines. Connection refused: verify server/listener and container network from the actual gateway namespace. 400: inspect schema and model capability; never blindly drop required parameters. OOM: reduce backend memory pressure and inspect concurrent apps; gateway retries do not solve memory. Use sanitized logs and optional [Prometheus metrics](https://docs.litellm.ai/docs/proxy/prometheus) if cost justified; verify metric support. Upgrade by snapshotting configs/DB, reviewing advisories/release notes, staging approved version, running acceptance then switching clients; rollback prior version/config with compatible database backup. Stop the new process/container before returning clients to prior endpoint. Remove isolated environment/container only after authorization, not user model data or shared DB.
