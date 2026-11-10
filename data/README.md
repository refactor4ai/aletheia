# data/

Local working data for the corpus engine. **Contents are not committed**: third-party texts carry their own licences, and the raw snapshots are large (about 650 MB).

| Folder | Written by | Rule |
|---|---|---|
| `raw/` | `packages/ingestion/scripts/acquire.py` | Immutable upstream snapshots. Never edit by hand. |
| `normalized/` | `packages/ingestion/scripts/normalize_*.py` | Derived records. Every row keeps `source_id`, `source_version_id`, and the source-local reference. |
| `manifests/` | `acquire.py` | Acquisition runs, licence metadata, SHA-256 inventory. Paths are relative to the repository root. |

To recreate this folder from scratch, run the quick start in the root [README](../README.md).
