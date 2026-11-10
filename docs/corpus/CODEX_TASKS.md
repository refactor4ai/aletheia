# Codex Build Tasks

Use these tasks in order after opening the repository.

## Task 1 — Robust USFM adapter
Replace the proof-of-concept parser with a maintained USFM 3.x parser or a well-tested internal parser. Preserve paragraph/poetry/section headings, footnotes, cross references, word-level markup, milestones, verse bridges and chapter introductions. Add fixture-driven tests.

## Task 2 — OSHB adapter
Parse OSIS XML from `data/raw/oshb`. Preserve `osisID`, word IDs, lemma, morphology, cantillation, vowel points and XML source locations. Keep WLC base text and OSHB annotations separately attributable.

## Task 3 — SBLGNT adapter
Inspect the official source repository and its README/licence. Parse XML/text while preserving Greek Unicode, punctuation, paragraph boundaries and edition-specific reading. Add book/chapter/verse coverage checks.

## Task 4 — STEPBible dataset adapters
Inventory all TSV and lexicon files. Create a dataset-level registry with exact upstream path, source, licence and attribution. Do not ingest any ESV translation text unless independently licensed.

## Task 5 — Canon and versification
Implement canon profiles: Protestant 66-book, Catholic, Orthodox families and source-specific orderings. Store source references and versification profile independently. Do not infer cross-tradition equivalence by book name alone.

## Task 6 — PostgreSQL staging
Create migrations for source, source_version, license, acquisition_run, text_edition, work, book, passage, token, lemma, morphology_feature and text_alignment. Include uniqueness and provenance constraints.

## Task 7 — Quality gates
Test missing/duplicate references, unexpected book counts, empty passages, Unicode normalization, Hebrew/Greek codepoints, orphan tokens, invalid morphology, and hash drift. Produce a machine-readable validation report.

## Task 8 — Graph projection
Project validated entities and relationships to Neo4j only after relational staging passes. Keep evidence and scholarly interpretation distinct from canonical text.
