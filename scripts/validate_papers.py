#!/usr/bin/env python3
"""Validate papers.json against the codes index.html understands.

Fails (exit 1) on errors; prints GitHub Actions warnings for things worth a look.
Topic and priority codes are read from index.html so the two files can't drift apart.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = {"id": str, "t": str, "a": str, "cat": str, "src": str, "loc": str, "aw": str, "n": str}
ID_RE = re.compile(r"^[A-Za-z0-9_-]{10}$")
LOC_RE = re.compile(r"^(Atlanta|Sydney|Paris) · Poster Session \d+ · #[APS]\d+$")
AWARDS = {"", "Oral", "Spotlight"}

errors, warnings = [], []


def codes_from_html(name):
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(rf"const {name}=\{{(.*?)\}}", html)
    if not m:
        sys.exit(f"Could not find `const {name}={{...}}` in index.html")
    return set(re.findall(r"(\w+):", m.group(1)))


def main():
    topics, tiers = codes_from_html("T"), codes_from_html("TIER")
    try:
        papers = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"papers.json is not valid JSON: {e}")
    if not isinstance(papers, list) or not papers:
        sys.exit("papers.json must be a non-empty list")

    for i, p in enumerate(papers):
        where = f"entry {i} ({p.get('id', '?') if isinstance(p, dict) else '?'})"
        if not isinstance(p, dict):
            errors.append(f"{where}: not an object")
            continue
        before = len(errors)
        for k, typ in REQUIRED.items():
            if k not in p:
                errors.append(f"{where}: missing field '{k}'")
            elif not isinstance(p[k], typ):
                errors.append(f"{where}: '{k}' must be a string")
        extra = set(p) - set(REQUIRED)
        if extra:
            warnings.append(f"{where}: unknown fields {sorted(extra)}")
        if len(errors) > before:
            continue
        if not ID_RE.match(p["id"]):
            errors.append(f"{where}: id '{p['id']}' doesn't look like an OpenReview id")
        if not p["t"].strip():
            errors.append(f"{where}: empty title")
        if p["cat"] not in topics:
            errors.append(f"{where}: cat '{p['cat']}' not in {sorted(topics)}")
        if p["src"] not in tiers:
            errors.append(f"{where}: src '{p['src']}' not in {sorted(tiers)}")
        if not LOC_RE.match(p["loc"]):
            warnings.append(f"{where}: unusual poster location '{p['loc']}'")
        if p["aw"] not in AWARDS:
            errors.append(f"{where}: aw '{p['aw']}' not in {sorted(AWARDS)}")
        if not p["a"].strip():
            warnings.append(f"{where}: no authors")
        if not p["n"].strip():
            warnings.append(f"{where}: no note")

    ids = Counter(p.get("id") for p in papers if isinstance(p, dict))
    titles = Counter(p.get("t", "").strip().lower() for p in papers if isinstance(p, dict))
    errors.extend([f"duplicate id '{k}' ({v}x)" for k, v in ids.items() if v > 1])
    errors.extend([f"duplicate title '{k}' ({v}x)" for k, v in titles.items() if k and v > 1])

    locs = Counter(p.get("loc") for p in papers if isinstance(p, dict))
    for loc, v in locs.items():
        if v > 1:
            names = [p["t"][:40] for p in papers if p.get("loc") == loc]
            errors.append(f"poster board '{loc}' (same session) shared by {v} papers: {names}")

    for w in warnings:
        print(f"::warning file=papers.json::{w}")
    for e in errors:
        print(f"::error file=papers.json::{e}")
    print(f"{len(papers)} papers, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
