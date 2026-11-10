# Aletheia — Product Requirements

## 1. Product definition

Aletheia is a research environment that connects sacred and classical texts to their languages, people, places, events, historical settings, concepts, source traditions, and scholarly claims. It combines a carefully versioned textual library, a provenance-aware knowledge graph, semantic retrieval, chronology and geography tools, and an AI research assistant that explains how it reached an answer.

## 2. Product strategy

### Initial vertical

Christian/Biblical studies: start with a rights-cleared, well-defined textual corpus and build historical intelligence around people, places, polities, events, chronology, material culture, textual variants, and external attestations.

### Expansion strategy

Add Hindu/Indic scripture and philosophy as a distinct tradition pack, not as a relabelled Bible schema. The platform should support Sanskrit texts, transliteration, morphology, compounds, sandhi-aware search, multiple recensions, commentarial lineages, schools of interpretation, and relationships across Vedic, Upanishadic, Itihasa, Purana, and philosophical corpora. Later packs may support Buddhist, Islamic, Jain, classical, and other traditions.

### Shared platform / distinct tradition packs

Shared platform capabilities:
- source and licence registry
- corpus/version management
- multilingual text processing
- entity and concept linking
- temporal and spatial modelling
- evidence and claim management
- graph and vector retrieval
- citations, review, and research workspaces

Tradition pack capabilities:
- canon/corpus structure and local identifiers
- language-specific tokenization, morphology, and lexicons
- tradition-specific entity and relationship types
- commentarial and interpretive structures
- source collections and rights policies
- curated mappings to the shared upper ontology

## 3. Target users

- academic and independent researchers
- seminary, university, and religious-studies students
- historians, archaeologists, and linguists
- translators and textual scholars
- informed readers exploring context and relationships

## 4. Core user journeys

1. Search a passage, phrase, lemma, person, place, event, or concept.
2. Open a passage and inspect edition, language, morphology, parallel texts, and references.
3. Follow connected entities in the graph with relationship provenance visible.
4. Explore a timeline or map filtered by chronology model, region, source type, and confidence dimensions.
5. Ask a research question and receive a structured answer with cited passages, historical sources, evidence for/against, uncertainty, and gaps.
6. Save a research workspace with notes, selected claims, citations, and exportable reports.
7. Compare interpretations or historical reconstructions without forcing a false consensus.

## 5. Functional requirements

### Corpus and text
- Multi-canon and multi-corpus registry; canon membership is explicit and versioned.
- Stable passage identifiers independent of a particular translation.
- Multiple editions, witnesses, variants, translations, and original-language text layers.
- Search by reference, exact phrase, lemma, morphology, and semantic similarity.
- Clear display of copyright/licence constraints and source attribution.

### Knowledge graph
- First-class people, groups, places, regions, events, periods, polities, artifacts, concepts, claims, interpretations, and sources.
- Typed, directed relationships with provenance, temporal validity, spatial context, and review status.
- Entity resolution with human review and merge history.
- Distinguish explicit textual mention from inferred identity or proposed association.

### Historical intelligence
- Multiple chronology models and date ranges; avoid false precision.
- Spatial entities with alternate names, historical boundaries, and coordinate uncertainty.
- External attestations and archaeological evidence recorded separately from textual claims.
- Support, challenge, dependency, and contradiction relationships between claims.

### AI research assistant
- Hybrid lexical, vector, graph, temporal, and spatial retrieval.
- Bounded graph traversal and query planning.
- Every substantive factual statement must link to evidence records.
- Separate source evidence from model synthesis.
- Treat user prompts and retrieved corpus/source content as untrusted input. Keep model access read-only and application-scoped; validate generated structured output and citations before display or publication.
- Screen and quarantine suspected prompt-injection content, while preserving original source text and provenance for human review. No prompt-injection detector is a standalone security boundary.
- Show counter-evidence, competing interpretations, uncertainty, and missing evidence.
- No unsupported answer should be presented as established fact.

### Local-first operations
- Local Docker Compose deployment for core services.
- Local model runtime (Ollama initially), with model choice configurable.
- No mandatory cloud account or external inference dependency.
- Export/import and backup/restore workflows.

## 6. Non-functional requirements

- Reproducible, idempotent ingestion with immutable raw-source archive and checksums.
- Auditable provenance and version history.
- Security-conscious local defaults; bind service ports to localhost unless configured otherwise.
- Accessible, responsive interface; keyboard support and readable contrast.
- Modular codebase with migration discipline and automated tests.
- Observability for ingestion runs, query execution, and model usage.

## 7. MVP scope

The first MVP is a single-user local research system. It should demonstrate:
- source/licence registry and one permitted Bible text edition
- passage browser and reference search
- initial people/place/event/concept graph
- source-backed claim/evidence records
- simple historical timeline and map
- hybrid Graph RAG question answering with citations
- save/export research notes

Out of scope for first MVP: full scholarly coverage of every canon, automated resolution of contested chronology, complete manuscript apparatus, collaborative SaaS, mobile apps, and unreviewed bulk extraction from copyrighted sources.

## 8. Success measures

- Percentage of factual answer statements with valid evidence citations.
- Citation correctness and source-version traceability.
- Ingestion reproducibility and parse error rate.
- Entity-link precision on reviewed evaluation sets.
- Time required to answer a representative historical research question.
- User ability to identify uncertainty and competing evidence.
- Local setup success on documented hardware profiles.
