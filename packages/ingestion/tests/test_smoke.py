from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]  # packages/ingestion
REPO=ROOT.parents[1]
def test_source_registry_has_expected_sources():
    data=json.loads((ROOT/"config/sources.json").read_text(encoding="utf-8"))
    ids={x["id"] for x in data["sources"]}
    assert {"webu","oshb","sblgnt","stepbible"} <= ids
def test_docs_exist():
    assert (ROOT/"AGENTS.md").exists()
    assert (REPO/"docs/corpus/INGESTION_CONTRACT.md").exists()
