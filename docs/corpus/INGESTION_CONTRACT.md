# Ingestion Contract

## Canonical record shape (JSONL staging)

```json
{
  "record_type": "verse",
  "tradition_id": "biblical",
  "work_id": "WEBU",
  "edition_id": "WEBU-2026-10-30",
  "language": "en",
  "book_code": "GEN",
  "book_name": "Genesis",
  "chapter": 1,
  "verse": "1",
  "source_ref": "GEN.1.1",
  "text": "In the beginning...",
  "source_id": "ebible-webu",
  "source_version_id": "retrieval-specific-version",
  "source_format": "USFM",
  "license_id": "public-domain",
  "normalization_profile": "aletheia-usfm-v1"
}
```

## Rules
- `verse` is a string, not an integer, because USFM can encode verse bridges and sub-verse segments.
- `source_ref` preserves the original book/chapter/verse reference.
- `text` is the text content only; footnotes, cross references, headings and paragraph markers must be represented as separate structured annotations in the full parser.
- The supplied normalizer is a deliberately conservative first pass. It handles basic `\id`, `\c`, `\v` markers and strips common character styles. It is not a complete USFM 3.0 parser.
- Never discard the raw USFM. The normalized JSONL is a derived representation.
- Store original language and translation records separately. Alignments are separate assertions with provenance.
