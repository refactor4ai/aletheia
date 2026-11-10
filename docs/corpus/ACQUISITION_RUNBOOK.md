# Acquisition Runbook

## Before downloading
- Check upstream landing page and licence notices.
- Ensure sufficient disk space (STEPBible repository can be larger than a single Bible text).
- Run from a network-enabled environment.
- Keep a dated source snapshot.

## First run
```bash
python packages/ingestion/scripts/acquire.py --all
python packages/ingestion/scripts/validate.py
```

## Refresh
`--refresh` performs a fast-forward Git pull and replaces the WEBU ZIP. For reproducible releases, prefer a clean new acquisition directory or pin repository commits in a release manifest rather than refreshing in place.

## Manual inspection
- WEBU: inspect `data/raw/webu/extracted/` for USFM book files and verify 66 expected book identifiers.
- OSHB: inspect OSIS files and repository licence.
- SBLGNT: inspect repository README and source data file; retain its commit hash.
- STEPBible: inventory TSV/OSIS files and dataset-level licence metadata before selecting files.

## Data integrity
`checksums.sha256` covers all acquired files inventoried at run time, excluding `.git` internals. For Git sources, also preserve the commit SHA. If you modify or transform data, write outputs to `data/normalized/` and never overwrite `data/raw/`.
