#!/usr/bin/env python3
"""Conservative first-pass USFM chapter/verse normalizer to JSONL.

This is not a complete USFM 3.0 parser. Raw USFM remains authoritative.
"""
import json, re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]  # repository root
RAW=ROOT/"data/raw/webu"
OUT=ROOT/"data/normalized/webu_passages.jsonl"
BOOK_NAMES={
"GEN":"Genesis","EXO":"Exodus","LEV":"Leviticus","NUM":"Numbers","DEU":"Deuteronomy",
"JOS":"Joshua","JDG":"Judges","RUT":"Ruth","1SA":"1 Samuel","2SA":"2 Samuel",
"1KI":"1 Kings","2KI":"2 Kings","1CH":"1 Chronicles","2CH":"2 Chronicles","EZR":"Ezra",
"NEH":"Nehemiah","EST":"Esther","JOB":"Job","PSA":"Psalms","PRO":"Proverbs","ECC":"Ecclesiastes",
"SNG":"Song of Solomon","ISA":"Isaiah","JER":"Jeremiah","LAM":"Lamentations","EZK":"Ezekiel",
"DAN":"Daniel","HOS":"Hosea","JOL":"Joel","AMO":"Amos","OBA":"Obadiah","JON":"Jonah",
"MIC":"Micah","NAM":"Nahum","HAB":"Habakkuk","ZEP":"Zephaniah","HAG":"Haggai","ZEC":"Zechariah",
"MAL":"Malachi","MAT":"Matthew","MRK":"Mark","LUK":"Luke","JHN":"John","ACT":"Acts","ROM":"Romans",
"1CO":"1 Corinthians","2CO":"2 Corinthians","GAL":"Galatians","EPH":"Ephesians","PHP":"Philippians",
"COL":"Colossians","1TH":"1 Thessalonians","2TH":"2 Thessalonians","1TI":"1 Timothy","2TI":"2 Timothy",
"TIT":"Titus","PHM":"Philemon","HEB":"Hebrews","JAS":"James","1PE":"1 Peter","2PE":"2 Peter",
"1JN":"1 John","2JN":"2 John","3JN":"3 John","JUD":"Jude","REV":"Revelation"}

def strip_markers(s):
    # Remove common USFM character styles while retaining enclosed text.
    s=re.sub(r"\\\+?[a-zA-Z0-9-]+\*?", " ", s)
    s=re.sub(r"\s+", " ", s)
    return s.strip()

def main():
    candidates=list((RAW/"extracted").rglob("*.usfm")) if (RAW/"extracted").exists() else []
    if not candidates:
        candidates=list(RAW.rglob("*.usfm"))
    if not candidates:
        raise SystemExit("No .usfm files found. Acquire WEBU first.")
    OUT.parent.mkdir(parents=True,exist_ok=True)
    records=[]
    for file in candidates:
        text=file.read_text(encoding="utf-8-sig",errors="strict")
        book=None; chapter=None
        # Marker scan is deliberately simple; one USFM book per file expected.
        pattern=re.compile(r"\\(id|c|v)\s+([^\s\\]+)")
        matches=list(pattern.finditer(text))
        for i,m in enumerate(matches):
            marker,val=m.group(1),m.group(2)
            start=m.end()
            end=matches[i+1].start() if i+1<len(matches) else len(text)
            body=text[start:end]
            if marker=="id":
                book=val.upper()
            elif marker=="c":
                try: chapter=int(val)
                except ValueError: chapter=None
            elif marker=="v" and book and chapter is not None:
                verse=val
                clean=strip_markers(body)
                if clean:
                    records.append({
                        "record_type":"verse","tradition_id":"biblical","work_id":"WEBU",
                        "edition_id":"WEBU-upstream-current","language":"en",
                        "book_code":book,"book_name":BOOK_NAMES.get(book,book),
                        "chapter":chapter,"verse":verse,
                        "source_ref":f"{book}.{chapter}.{verse}","text":clean,
                        "source_id":"webu","source_version_id":"see data/manifests/latest_acquisition.json",
                        "source_format":"USFM","license_id":"public-domain",
                        "normalization_profile":"aletheia-usfm-v1"
                    })
    with OUT.open("w",encoding="utf-8") as f:
        for rec in records: f.write(json.dumps(rec,ensure_ascii=False)+"\n")
    print(f"Wrote {len(records)} verse records to {OUT}")
    if not records: raise SystemExit("No verse records produced; inspect USFM marker layout.")

if __name__=="__main__": main()
