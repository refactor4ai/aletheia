# Security Policy

## Reporting a vulnerability

Please **do not** open a public issue for security problems. Use GitHub's private vulnerability reporting ("Security" tab → "Report a vulnerability") on this repository. Include the steps to reproduce and the impact.

## Scope of particular interest

- Prompt injection through ingested or user-supplied content (see [docs/research/LLM_SECURITY.md](docs/research/LLM_SECURITY.md))
- Unsafe archive extraction or path traversal in the ingestion engine
- Services binding to non-local interfaces by default
- Credential or secret leakage
