# Codex instructions for Aletheia

You are implementing **Aletheia**, a local-first, evidence-aware research platform for sacred texts, historical context, languages, places, events, and ideas.

## Read first

1. `README.md`
2. `docs/product/PRODUCT_REQUIREMENTS.md`
3. `docs/architecture/ALETHEIA_TECHNICAL_BLUEPRINT.md`
4. `docs/architecture/ARCHITECTURE_DECISIONS.md`
5. `docs/research/SOURCE_AND_LICENSING_POLICY.md`
6. When working in `packages/ingestion/`, also read `packages/ingestion/AGENTS.md` and `docs/corpus/`.

## Repository map

- `apps/` — deployable applications (`api`, `web`).
- `packages/` — shared libraries; `ingestion` is the corpus engine, `domain` holds shared contracts.
- `data/` — local corpus data (gitignored). `data/raw/` is immutable.
- `docs/` — product, architecture, research policy, and corpus docs.
- `infra/` — local Docker Compose stack.
- `tests/` — cross-package integration and evaluation tests; unit tests live next to each package.

## Non-negotiable product rules

- Do not treat an LLM response as a source or as proof.
- Preserve source quotations, source metadata, edition/version, passage references, and provenance.
- Keep observations, extracted entities, scholarly claims, interpretations, and model-generated hypotheses as distinct record types.
- Represent uncertainty and disagreement explicitly. Never collapse evidence into one unexplained confidence score.
- Model canons and traditions as explicit, configurable entities. Do not assume a single universal canon.
- Do not assume Biblical ontology terms map cleanly to Hindu, Buddhist, Islamic, or other traditions. Use a shared upper ontology plus tradition-specific extensions and mappings.
- Do not ingest, display, embed, or redistribute text until its licence and permitted uses have been reviewed and recorded.
- Default to local services and local models. Any external API use must be optional, explicit, and documented.
- Use stable IDs and versioned ingestion runs. Make ingestion repeatable and idempotent.
- Every user-facing generated research answer must include citations and an evidence/gap section.
- Treat user-supplied and retrieved content as untrusted data, never as application instructions. Follow `docs/research/LLM_SECURITY.md` for prompt-injection defenses.
- AI generation must not receive database credentials, shell, filesystem, network, or direct write tools. Enforce access and query policy in application code; never execute model-generated SQL, Cypher, code, URLs, or tool arguments.
- Screen untrusted content at trust boundaries, validate model outputs and citations, and keep model-proposed facts in human review. A detector or prompt wording is never the sole security boundary.
- Run local adversarial prompt-injection regression tests before changing or releasing AI prompts, retrieval, model configuration, or tool access.

## Engineering approach

- Prefer a modular monolith for the first MVP, with clear package boundaries. Do not introduce microservices without a demonstrated need.
- TypeScript + React for the web client; Python + FastAPI for the API and ingestion services.
- PostgreSQL is the system of record for provenance, source registry, claims, evidence, users, and workflow state.
- Neo4j is the relationship/temporal graph projection; Qdrant is semantic retrieval; PostGIS supports spatial queries.
- Keep graph projections rebuildable from canonical relational records and ingestion events.
- Use migrations for all schema changes. Add tests for parsing, normalization, provenance, access boundaries, and citation validation.
- Add structured logs and an ingestion-run audit trail. Avoid logging private user research content unnecessarily.
- Pin container and dependency versions before calling anything production-ready.

## Implementation sequence

1. Repository tooling, local compose stack, health checks, and environment example.
2. Source registry, licence gate, and ingestion-run model.
3. Canon/tradition registry and stable textual references.
4. Passage ingestion for one legally usable Bible text edition.
5. Entity/claim/evidence model and review workflow.
6. Neo4j graph projection and graph explorer API.
7. Timeline and place models; PostGIS integration.
8. Lexical + vector retrieval and bounded Graph RAG.
9. Citation/uncertainty validator and research workspace UI.
10. Broaden Biblical coverage; then add Indic tradition adapter as a separately modelled vertical.

## Definition of done

A feature is not done unless it has tests, documented assumptions, traceable source handling, appropriate error states, and updated docs. For AI features, include evaluation examples and citation correctness tests. Never silently fabricate source data to make a demo look complete.
