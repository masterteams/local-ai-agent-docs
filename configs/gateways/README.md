# Gateway configuration templates

Examples only, not deployable until placeholders are replaced and version/OS/backend checked. Copy to a private working directory outside Git. Do not put real secrets into these files or commit environment files.

- [Ollama example](ollama-low-memory.env.example): initial backend limits.
- [LiteLLM native Ollama](litellm-ollama.example.yaml): one local route, runtime-owned queue.
- [LiteLLM OpenAI-compatible](litellm-openai-compatible.example.yaml): alternative one local route.
- [LiteLLM reject-only overlay](litellm-reject-limit.example.yaml): merge into chosen config manually only if rejecting excess is desired; not a waiting queue.
- [LiteLLM dynamic queue overlay](litellm-dynamic-queue.example.yaml): optional >=1.111.0 non-streaming congestion feature; requires private Redis, not a global scheduler.
- [9Router environment](9router.env.example): field list for private launch; use appropriate native or container addresses.

Do not combine the two route templates blindly or merge incompatible policies. Resolve exact model identifiers from actual runtime, verify ports, secret handling and client compatibility. For 9Router provider mappings use the dashboard rather than writing unverified internal SQLite/JSON format. Read [scheduling](../../docs/workflows/Multi-Client-Scheduling.md), [LiteLLM](../../docs/workflows/LiteLLM-Gateway.md), [9Router](../../docs/workflows/9Router-Gateway.md) and [acceptance](../../docs/reference/Gateway-Validation.md). YAML examples have not been loaded by a real gateway; check installed schemas.
