#!/usr/bin/env python3
"""Search the AI image library: python3 _build/lib_find.py electrical panel [--kind hero|texture|service-photo]"""
import json, sys
from pathlib import Path
L = Path(__file__).resolve().parent.parent / "_library"
args = sys.argv[1:]
kind = None
if "--kind" in args:
    i = args.index("--kind"); kind = args[i + 1]; del args[i:i + 2]
terms = [a.lower() for a in args]
for c in json.loads((L / "catalog.json").read_text()):
    hay = " ".join(str(v) for v in c.values()).lower()
    if (not kind or c["kind"] == kind) and all(t in hay for t in terms):
        print(f'{c["file"]}  [{c["trade"]}] {c["subject"]}  {c["width"]}x{c["height"]} {c["dominant_color"]}')
