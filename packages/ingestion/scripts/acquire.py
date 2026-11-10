#!/usr/bin/env python3
"""Acquire licensed Biblical corpus sources with provenance and SHA-256 manifests."""
from __future__ import annotations
import argparse, datetime as dt, hashlib, json, os, shutil, subprocess, sys, urllib.request, zipfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parents[1]   # packages/ingestion
ROOT = PKG_ROOT.parents[1]                        # repository root
DATA = ROOT / "data"
RAW = DATA / "raw"
MANIFESTS = DATA / "manifests"
REGISTRY = json.loads((PKG_ROOT / "config" / "sources.json").read_text(encoding="utf-8"))

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def run_git(url: str, dest: Path, refresh: bool = False):
    if dest.exists():
        if not refresh:
            print(f"[skip] {dest} already exists (use --refresh to update)")
            return
        subprocess.run(["git", "-C", str(dest), "pull", "--ff-only"], check=True)
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--depth", "1", url, str(dest)], check=True)

def download_zip(url: str, dest: Path, refresh: bool = False):
    if dest.exists() and not refresh:
        print(f"[skip] {dest} already exists (use --refresh to replace)")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent":"AletheiaCorpusAcquirer/1.0"})
    with urllib.request.urlopen(req, timeout=90) as response, tmp.open("wb") as out:
        shutil.copyfileobj(response, out)
    if not zipfile.is_zipfile(tmp):
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"Downloaded file is not a ZIP archive: {url}")
    tmp.replace(dest)

def inventory(path: Path):
    result = []
    for p in sorted(path.rglob("*")):
        if p.is_file() and ".git" not in p.parts:
            result.append({"path":str(p.relative_to(ROOT)), "bytes":p.stat().st_size, "sha256":sha256(p)})
    return result

def main():
    ap = argparse.ArgumentParser()
    for flag in ("web","oshb","sblgnt","stepbible"):
        ap.add_argument(f"--{flag}", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--refresh", action="store_true")
    args = ap.parse_args()
    selected = set()
    if args.all: selected = {"webu","oshb","sblgnt","stepbible"}
    else:
        for flag, sid in (("web","webu"),("oshb","oshb"),("sblgnt","sblgnt"),("stepbible","stepbible")):
            if getattr(args, flag): selected.add(sid)
    if not selected:
        ap.error("Choose --all or one or more of --web --oshb --sblgnt --stepbible")
    RAW.mkdir(parents=True, exist_ok=True); MANIFESTS.mkdir(parents=True, exist_ok=True)
    run = {"run_id":dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
           "retrieved_at_utc":dt.datetime.now(dt.timezone.utc).isoformat(),
           "sources":{}}
    for source in REGISTRY["sources"]:
        sid = source["id"]
        if sid not in selected: continue
        dest = RAW / sid
        print(f"[acquire] {source['name']}")
        if source["acquire_method"] == "http_zip":
            dest.mkdir(parents=True, exist_ok=True)
            archive = dest / (sid + ".zip")
            download_zip(source["download_url"], archive, args.refresh)
            with zipfile.ZipFile(archive) as zf:
                bad = zf.testzip()
                if bad: raise RuntimeError(f"Corrupt archive member: {bad}")
                # Extract without allowing path traversal.
                for member in zf.infolist():
                    target = (dest / "extracted" / member.filename).resolve()
                    base = (dest / "extracted").resolve()
                    if base not in target.parents and target != base:
                        raise RuntimeError(f"Unsafe archive path: {member.filename}")
                zf.extractall(dest / "extracted")
        else:
            run_git(source["repository"], dest, args.refresh)
        entry = dict(source)
        entry["local_path"] = str(dest.relative_to(ROOT))
        if (dest / ".git").exists():
            try:
                entry["git_commit"] = subprocess.check_output(["git","-C",str(dest),"rev-parse","HEAD"],text=True).strip()
            except subprocess.CalledProcessError: pass
        entry["files"] = inventory(dest)
        run["sources"][sid] = entry
        print(f"[ok] {sid}: {len(entry['files'])} files inventoried")
    out = MANIFESTS / f"acquisition_{run['run_id']}.json"
    out.write_text(json.dumps(run,indent=2,ensure_ascii=False),encoding="utf-8")
    (MANIFESTS/"latest_acquisition.json").write_text(json.dumps(run,indent=2,ensure_ascii=False),encoding="utf-8")
    lines = []
    for src in run["sources"].values():
        for item in src["files"]:
            lines.append(f"{item['sha256']}  {item['path']}")
    (MANIFESTS/"checksums.sha256").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"\nCompleted. Manifest: {out}")

if __name__ == "__main__":
    try: main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr); raise
