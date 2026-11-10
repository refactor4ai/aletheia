# Suggested Data Model

## Core entities
- `Tradition`: Biblical, Indic, Buddhist, etc.
- `Canon`: canon definition/version and book order.
- `Work`: Bible, Gospel, letter, commentary, etc.
- `Book`, `Chapter`, `Passage`, `Verse`
- `TextEdition`: translation or critical edition
- `TextWitness`: manuscript or textual witness
- `TextReading`, `TextVariant`
- `Token`, `Lemma`, `MorphologyFeature`, `LexicalSense`
- `Source`, `SourceVersion`, `License`, `AcquisitionRun`
- `Citation`, `Claim`, `EvidenceItem`, `Interpretation`

## Critical distinctions
- A translation is not the original-language text.
- A critical edition is not an individual manuscript witness.
- A lemma is not a translation gloss.
- A source's copyright/licence is not necessarily the licence of every component it references.
- Canon membership is versioned. Catholic, Orthodox, Protestant and other canons must not be forced into one 66-book list.
- Verse references are edition/versification-sensitive. Keep upstream locators.

## Relational staging tables
`source`, `source_version`, `license`, `acquisition_run`, `text_edition`, `work`, `book`, `passage`, `token`, `lemma`, `morphology_feature`, `text_alignment`, `citation`, `claim`, `evidence_item`.

Use UUID primary keys; unique constraints on source/version/local reference; JSONB for source-specific markup; separate temporal assertions from text content.
