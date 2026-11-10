#!/usr/bin/env python3
"""Validate acquisition manifests and checksum inventory."""
import hashlib, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]  # repository root
manifest=ROOT/"data/manifests/latest_acquisition.json"
if not manifest.exists():
    print("No acquisition manifest found. Run packages/ingestion/scripts/acquire.py first."); sys.exit(2)
obj=json.loads(manifest.read_text(encoding="utf-8"))
errors=[]; total=0
for sid, source in obj.get("sources",{}).items():
    p=ROOT/source["local_path"]
    if not p.exists(): errors.append(f"{sid}: missing path {p}"); continue
    for item in source.get("files",[]):
        f=ROOT/item["path"]
        if not f.exists(): errors.append(f"missing file: {item['path']}"); continue
        h=hashlib.sha256(f.read_bytes()).hexdigest()
        if h != item["sha256"]: errors.append(f"checksum mismatch: {item['path']}")
        total += 1
print(f"Sources: {len(obj.get('sources',{}))}; files checked: {total}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("PASS: all recorded files exist and match their acquisition checksums.")
