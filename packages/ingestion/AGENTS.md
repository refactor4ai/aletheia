# AGENTS.md — Aletheia Biblical Corpus Acquisition

## Mission
Build a reproducible, provenance-preserving Biblical corpus acquisition and ingestion subsystem for Aletheia. The first target is a complete 66-book Protestant canon in English, with original-language Hebrew OT and Greek NT research layers.

## Non-negotiable rules
- Never silently change or normalize the raw source files. Raw inputs are immutable.
- Every acquired asset must have source URL, source name, edition/version, retrieval timestamp, licence, attribution, SHA-256, and local path recorded.
- Treat a translation, manuscript witness, critical edition, and linguistic annotation as distinct entities.
- Do not infer that all books are present merely because a ZIP downloaded successfully. Validate book coverage and record exceptions.
- Do not collapse verse numbering across versification systems. Store the upstream reference and a normalized internal locator separately.
- Keep Unicode exactly; do not ASCII-fold Hebrew or Greek.
- Preserve cantillation, vowel points, combining marks, morphology, lemmas, and word identifiers when present.
- Never acquire copyrighted texts without an explicit licence. The ESV-tagged STEPBible data is not permission to redistribute the ESV text.
- Record every licence at dataset/file level where the repository contains mixed sources.
- Do not use a single opaque confidence score for textual or historical claims.
- AI-generated entities, dates, and links must be marked as derived hypotheses and never written into the source text layer.

## Architecture
- Raw archive layer: immutable source snapshots.
- Manifest layer: source registry, acquisition event, checksums, version metadata.
- Parsing layer: source-specific adapters (USFM, OSIS XML, TEI/XML, TSV).
- Canonical text model: Work > Book > Chapter > Verse/Passage > Token.
- Witness/edition model: TextEdition, TextWitness, TextVariant, Reading.
- Linguistic layer: Token, Lemma, MorphologyFeature, LexicalSense, Alignment.
- Evidence layer: Source, SourceVersion, Claim, EvidenceItem, Citation.
- All normalized rows must retain `source_id`, `source_version_id`, and source-local reference.

## First implementation milestones
1. Make acquisition idempotent and resumable.
2. Add robust USFM parsing with book code, chapter, verse, paragraph, poetry, footnote, cross-reference and section marker handling.
3. Add OSHB OSIS adapter preserving word IDs, lemmas, morphology, cantillation and milestones.
4. Add SBLGNT XML/text adapter preserving Greek Unicode and edition metadata.
5. Add STEPBible TSV adapters with explicit dataset-level licensing.
6. Validate canon coverage, duplicate refs, empty verses, encoding, checksums and unexpected file changes.
7. Export normalized records to PostgreSQL staging tables and Neo4j only after validation.

## Coding standards
- Python 3.10+; type hints; pathlib; no shell=True.
- Use subprocess argument arrays for Git.
- Fail loudly on network, archive, or parse errors; do not report a partial download as success.
- Never overwrite an existing raw source unless `--refresh` is supplied.
- Code and config live in `packages/ingestion/`; all data is written to the repository-level `data/` folder, with manifest paths relative to the repository root.
- Add tests for each parser and fixture.
- Keep credentials out of this repository.
