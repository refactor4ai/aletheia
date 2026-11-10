# Source, Data, and Licensing Policy

## Required source registry fields

- provider, dataset, edition/module, version, language, tradition, corpus/canon
- source URL and acquisition date
- copyright holder and licence identifier/text
- permitted actions: download, parse, store, index, embed, display, quote, redistribute
- attribution text and share-alike/non-commercial conditions
- checksum, source file manifest, and update/version history
- review status, reviewer, and notes

## Ingestion gate

A source may not enter the production corpus until its licence has been reviewed for the exact intended use. Permission to download is not automatically permission to embed, display, quote extensively, or redistribute. Treat model training, vector indexing, and public display as separate usage questions where the licence requires it.

## Candidate Biblical resources captured in the blueprint

The technical blueprint identifies candidate resources and project-specific licence notes, including STEPBible Data, Open Scriptures Hebrew Bible, ETCBC BHSA, SBL Greek New Testament, CrossWire SWORD modules, and OSIS. These are candidates for review, not blanket permission to ingest. Verify the current terms for each exact version and intended operation before use.

## Future Indic/Sanskrit sources

Do not assume a text is public domain merely because it is ancient. Modern editions, translations, critical apparatus, transliterations, annotations, dictionaries, and digital encodings may have separate rights. Record source lineage and distinguish underlying work from the modern digital edition.

## Provenance rules

- Preserve original files immutably where permitted.
- Calculate checksums and record acquisition metadata.
- Store normalized records with links to source version and exact location.
- Record parser and extraction version for every derived record.
- Keep human-reviewed corrections and model-generated suggestions distinguishable.
- Provide takedown and re-indexing procedures if rights status changes.

## Untrusted source content and AI prompt injection

Imported texts and documents are evidence, not instructions. A source may contain direct or hidden prompt-injection content, including OCR artifacts and Unicode/control-character variants. Preserve raw files unchanged, retain provenance and trust labels on extracted chunks, and keep suspicious chunks out of model context pending review. A detector result does not change source provenance or establish that a source is safe. See `LLM_SECURITY.md` for the runtime trust boundaries, validation requirements, and open-source component choices.
