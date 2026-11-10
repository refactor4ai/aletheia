# Aletheia — Project Memory

## Purpose

Aletheia is the master brand for a local-first, multi-tradition research platform. It begins with Christian/Biblical research and is intended to expand to Hindu/Indic, Buddhist, Islamic, Jain, and other textual and philosophical traditions. Each tradition should retain its own corpus, ontology, language tools, historical context, and interpretive structures while using shared research infrastructure.

The original product goal is to represent the complete selected Biblical canon in an interconnected knowledge system: texts and words linked to entities, places, events, eras, external evidence, claims, and interpretations. Researchers should be able to ask what was happening in a period, who and what were involved, how passages and meanings connect, what evidence supports a claim, and what remains disputed or unknown. Aletheia is not a religion-specific reader or a chatbot, and it should not manufacture historical certainty.

## Origin and product direction

The work began with a request for a restrained, professional sci-fi investor infographic, then grew into a Codex-ready product blueprint and a Biblical corpus acquisition package. Aletheia was chosen over more scripture-specific names to leave room for a broader knowledge platform. Visual direction: premium and restrained, with a dark base and limited gold/ice-blue accents; emphasize the value proposition, architecture, capabilities, workspaces, and phased roadmap over decorative effects.

The user wants to develop this as a long-term software product, not a disposable demo. The primary intelligence priority is historical reconstruction: chronology, people, places, civilizations, context, evidence, and gaps. Linguistic and semantic research and theological/interpretive comparison are also important capabilities. Deployment should be local and self-hosted, without a required cloud AI service. The immediate development focus is a production-quality Biblical Corpus Acquisition and Ingestion Engine. Begin by auditing the repository, source rights, architecture, and parser/acquisition risks; propose a phased plan before substantial rewrites, then implement incrementally with tests, provenance, repeatability, and validation.

## Guiding commitments

- Evidence and provenance come before fluent synthesis. AI output is a hypothesis or aid, never a source or proof.
- Preserve the identity, version, licence, attribution, and exact location of each source and derived record.
- Keep source statements, observations, scholarly claims, interpretations, and model-generated hypotheses distinct.
- Represent uncertainty, disagreement, counter-evidence, and alternative chronologies explicitly; do not hide them in one confidence score.
- Treat canons, textual traditions, editions, witnesses, and versification systems as explicit, versioned entities.
- Use a shared upper ontology with tradition-specific structures and mappings; do not force Biblical categories onto other traditions.
- Prefer local services and models. External services must remain optional and explicit.

## Current corpus and implementation state

The repository contains product and architecture specifications plus a separate Biblical corpus acquisition package. Acquired sources include WEB Updated, OSHB, SBLGNT, and STEPBible datasets. Raw inputs and acquisition manifests are present; the normalized WEBU JSONL is an initial parser output and needs stronger USFM parsing, validation, and source-version linkage before it is treated as canonical. The main application is still a scaffold/specification, not a deployed product. No Indic corpus is currently present.

## Engineering and research guardrails

- Evidence and provenance come before fluent synthesis. AI output is a hypothesis or aid, never a source or proof.
- Preserve the identity, version, licence, attribution, and exact location of each source and derived record. Check permitted uses before acquisition, parsing, storage, indexing, display, or redistribution.
- Keep source statements, observations, scholarly claims, interpretations, and model-generated hypotheses distinct.
- Represent uncertainty, disagreement, counter-evidence, and alternative chronologies explicitly; do not hide them in one confidence score.
- Treat canons, textual traditions, editions, witnesses, and versification systems as explicit, versioned entities.
- Preserve Unicode and linguistic detail. Raw source files are immutable; normalized data must retain source and parser provenance.
- Prefer local services and models. External services remain optional and explicit.

## Build direction

Design the canonical knowledge model for broad, configurable canon and textual-tradition coverage from the beginning, while loading and validating the corpus in phases. Start with a clearly identified, rights-cleared English Bible and Hebrew OT/Greek NT research layers; add additional Biblical canons, witnesses, languages, historical and archaeological sources as source coverage and licences permit. A complete model does not mean an unreviewed bulk import.

The first research loop should locate a passage, connect it to reviewed entities and sources, inspect historical context, compare claims and evidence, and produce a cited result with uncertainty and gaps. Support lexical/linguistic, semantic, and graph retrieval, joined by temporal and spatial context. The main workspaces are scripture, knowledge graph, timeline, map, claims/evidence, and research assistant. Establish rights handling, stable identifiers, and repeatable ingestion before broad extraction or AI features. Keep the MVP a local-first modular monolith; PostgreSQL is canonical, with graph, vector, and spatial projections rebuildable from canonical records. Expand by adding tradition packs without conflating their corpora or interpretive systems.

## Origin reference

The project origin and decisions above are summarized from the user-provided conversation transcript, supplemented by the repository handoff and current corpus state.
