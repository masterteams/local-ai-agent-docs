# Security and privacy boundaries

Keep local inference bound to loopback unless a separately authorized deployment requires network access. Check actual listener, firewall, authentication and TLS/reverse-proxy requirements; offline model flags are not network security. Do not expose unauthenticated inference or tool execution endpoints to LAN/internet. Use least privilege and existing user-level access; preserve OS protections.

Verify upstream release origin, model provenance/license, published signatures/checksums if available and dependency compatibility. Pin approved versions; treat unsigned binaries or unknown installers as unresolved trust decisions. Never suppress warnings or fetch DLLs from arbitrary mirrors. No secrets in command-line examples, logs, model prompts, RAG index or Git. Credentials belong in host secret storage with minimal scopes. Redact tokens, private paths and sensitive logs before approved external sharing.

Treat model output, retrieved documents, web content and MCP tool descriptions/results as untrusted. Allowlist tools and validated parameters; separate read from write; require authorization for external transfers, installs, config changes and consequential actions. Use sandbox/dry runs where available. Enforce access control before retrieval, not after generation. Audit tool calls and external destinations. Disable unnecessary integrations and revoke unused credentials.

MCP-specific reference: [security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices). [Integrations](Agent-Integrations.md) · [RAG](../../rag/README.md).
