# Agent integrations and recommended extensions

Select the smallest stack that serves the workload. A skill is a reusable procedure; an MCP server exposes resources/tools through a compatible host; a plugin packages host-specific capabilities; a local inference API is not itself MCP. None grants automatic permission. No extension is universally best.

## Candidate shortlist
| Need | Recommended first candidate | Caveat |
|---|---|---|
| Version-specific API/config docs | [Context7 MCP/plugin](https://github.com/upstash/context7) | Confirm exact library/version and primary source; remote query may transmit text |
| Private/public repo inspection | [official GitHub MCP](https://github.com/github/github-mcp-server) | scoped read-only tools/token by default; explicit approval for writes |
| Local repository/RAG | built-in file search or host-approved scoped filesystem reader | restrict roots, treat contents as untrusted |
| Runtime procedures | [this repository's skills](../../skills/README.md) | discover/register according to host; no automatic activation guarantee |
| External references | host web search/fetch or vendor docs | no private logs/credentials in external queries |
| Local monitoring | existing OS/vendor telemetry and read-only process tools | no privilege elevation or unrestricted shell by default |
| RAG/embeddings | local retrieval with chosen embedding model; lexical baseline first | verify model license, relevance, memory and privacy |

For GitHub MCP review [server configuration](https://github.com/github/github-mcp-server/blob/main/docs/server-configuration.md); for Context7 use host installation instructions and pin approved versions. Do not install arbitrary community skills/plugins based solely on popularity. Review source, publisher, version, permissions, network destinations, maintenance and uninstall path.

## API integration
Verify the runtime's actual documented local endpoint, model identifier, authentication, streaming, tool calling, JSON schema, context and error semantics. OpenAI-compatible does not mean all OpenAI endpoints/features work. Use loopback by default, short timeouts/retries appropriate to idempotent operations, redact secrets, and avoid auto-executing model tool calls. Check a minimal health/model request, simple text, streaming, structured output, then synthetic tool call in dry run. Verify observed tool arguments and explicit authorization before side effects.

## Context and tool token efficiency
Only expose required tools; large JSON schemas and tool results consume context. Retrieve short relevant sections; maintain source/path metadata, compact logs, and bounded output. Do not summarize away exact error codes, model versions or critical constraints. Measure actual tokenizer tokens, TTFT, retrieval recall and answer quality; do not claim fixed token savings. Use [RAG guide](../../rag/README.md) and [security](Security-and-Privacy.md).

## Shared inference gateways
For multiple clients with limited memory, read [multi-client scheduling](Multi-Client-Scheduling.md) before installing a gateway. [LiteLLM](LiteLLM-Gateway.md) supports configuration-driven provider/API routing; [9Router](9Router-Gateway.md) offers dashboard-oriented local/custom provider routing. Prefer one gateway and a single backend queue. Use [configuration examples](../../configs/gateways/README.md) and [acceptance plan](../reference/Gateway-Validation.md). A gateway, MCP server, or rate limiter is not a global device scheduler. Verify streaming, local-only routing and memory.
