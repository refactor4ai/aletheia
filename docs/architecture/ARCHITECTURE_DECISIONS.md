# Architecture Decision Records

## ADR-001 — Local-first deployment

**Decision:** Core services run locally through Docker Compose; cloud services are optional adapters only.

**Reason:** Research privacy, reproducibility, user control, and predictable operating costs.

## ADR-002 — Modular monolith for MVP

**Decision:** Begin with a modular FastAPI backend and a React/TypeScript frontend. Keep ingestion and domain logic in separable packages, but do not split into microservices prematurely.

**Reason:** Faster iteration and simpler local operations while preserving clear boundaries.

## ADR-003 — Polyglot persistence with PostgreSQL as system of record

**Decision:** PostgreSQL stores canonical provenance, source/licence data, claims, evidence, and workflow state. Neo4j, Qdrant, and PostGIS serve graph, vector, and spatial workloads.

**Reason:** Each store has a clear purpose; projections can be rebuilt from canonical records.

## ADR-004 — Shared upper ontology plus tradition-specific extensions

**Decision:** Model cross-tradition common concepts in a small upper ontology, and define separate tradition packs with explicit mappings.

**Reason:** Biblical categories cannot safely be assumed to map directly to Hindu, Buddhist, Islamic, or other textual traditions.

## ADR-005 — Evidence dimensions instead of one AI confidence score

**Decision:** Store source quality, textual support, external attestation, archaeological support, linguistic support, chronological fit, disagreement, counter-evidence, and assumptions independently.

**Reason:** A single score hides the reason a claim is uncertain.

## ADR-006 — Rights-aware ingestion

**Decision:** Every dataset and edition passes a licence and permitted-use gate before ingestion, embedding, display, or redistribution.

**Reason:** Legal and ethical source handling is foundational, not an afterthought.

## ADR-007 — Prompt-injection defense in depth

**Decision:** Treat user and retrieved content as untrusted data. Enforce application-owned trust boundaries, least-privilege read-only retrieval, structured output validation, citation checks, and human review for proposed facts. Use local injection screening and adversarial evaluations as additional detection layers; never rely on prompt wording or a detector as the sole control.

**Reason:** Direct and indirect prompt injection cannot be reliably prevented inside the model. The impact must be limited by keeping model capabilities narrow and validating every downstream action in application code.

**Open-source components:** Promptfoo (MIT) for local adversarial regression testing; Pydantic/JSON Schema for structured request/output validation; optional self-hosted NeMo Guardrails (Apache-2.0) for policy-flow orchestration; evaluate a local detector such as JailGuard (MIT or Apache-2.0) behind an adapter before adoption. See `../research/LLM_SECURITY.md`; detector model support must be measured for each corpus language.
