# packages/ingestion: Corpus acquisition & ingestion engine

Reproducible, provenance-preserving acquisition and normalization of research-grade corpora, starting with the Biblical vertical.

Adapters share a common pipeline: **acquire (only when permitted) → checksum → parse → normalize → validate → stage → review → publish**. Every run must be idempotent and auditable, and must record the parser version, source version, licence decision, warnings, and record counts.

Read [AGENTS.md](AGENTS.md) before changing this package. The implementation contract is in [docs/corpus/INGESTION_CONTRACT.md](../../docs/corpus/INGESTION_CONTRACT.md). Source-specific details are in [docs/corpus/SOURCE_REGISTRY.md](../../docs/corpus/SOURCE_REGISTRY.md).

## What it does today

- Downloads the World English Bible Updated (66-book canon, public domain) in USFM.
- Clones the Open Scriptures Hebrew Bible (public-domain WLC text; CC BY 4.0 lemmas/morphology).
- Clones the SBL Greek New Testament (CC BY 4.0).
- Clones STEPBible Data (CC BY 4.0 research datasets for linguistic enrichment).
- Records source metadata, licence and attribution, timestamps, Git commits, and a SHA-256 inventory.
- Converts WEBU USFM chapter/verse markers into JSONL passage records. This is a first pass, not yet canonical.

## Usage

Run from the repository root:

```bash
pip install -r packages/ingestion/requirements-dev.txt

python packages/ingestion/scripts/acquire.py --all          # or --web --oshb --sblgnt --stepbible
python packages/ingestion/scripts/acquire.py --all --refresh # fast-forward Git sources, replace WEBU ZIP
python packages/ingestion/scripts/validate.py
python packages/ingestion/scripts/normalize_web_usfm.py
pytest packages/ingestion
```

Output goes to the repository-level [data/](../../data) folder:

```text
data/
  raw/{webu,oshb,sblgnt,stepbible}/   # immutable upstream snapshots
  normalized/webu_passages.jsonl
  manifests/{acquisition_<run>.json, latest_acquisition.json, checksums.sha256}
```

## Layout

| Path | Purpose |
|---|---|
| `config/sources.json` | Machine-readable source registry (URLs, licence, attribution, method) |
| `scripts/acquire.py` | Safe, repeatable downloader/cloner with manifest + checksums |
| `scripts/validate.py` | Verifies every inventoried file exists and matches its checksum |
| `scripts/normalize_web_usfm.py` | Initial USFM → JSONL normalizer |
| `tests/` | Smoke tests. Add fixture-driven tests for every parser. |

## Source and licensing rules

1. Keep upstream archives and repositories unchanged under `data/raw/`.
2. Never strip attribution or source/version metadata.
3. Do not mix translations, editions, versification systems, or textual witnesses as if they were one text.
4. Keep text content separate from linguistic annotations and from AI-generated enrichments.
5. A licence attached to one dataset does not automatically apply to another dataset in the same repository.
6. Do not ingest copyrighted translations without a licence that explicitly covers storage, transformation, embedding, and redistribution.
7. **OSHB:** the WLC text is public domain; lemma/morphology annotations are CC BY 4.0 and need attribution.
8. **SBLGNT:** keep the CC BY 4.0 attribution and a copy of or link to the licence.
9. **STEPBible:** credit "STEP Bible", link to https://www.STEPBible.org, and record modifications. ESV-tagged data does not grant rights to the ESV text.
10. **WEB:** "World English Bible" is an eBible.org trademark. Do not use the name for materially altered text.

This is technical guidance, not legal advice. Confirm current terms with each upstream source before public or commercial distribution.
