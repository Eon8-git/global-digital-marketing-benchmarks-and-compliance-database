#!/usr/bin/env python3
"""Automated schema, URL, date, summary-length, codebook, JSON, and parity validator."""
import csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HTTPS_RE = re.compile(r"^https://\S+$")

def load_csv(p):
    with open(p, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f); return r.fieldnames, list(r)

def main():
    errors = []
    _, cb_rows = load_csv(os.path.join(ROOT, "codebook.csv"))
    totals = {}
    for fn, id_col in [("benchmarks.csv", "benchmark_id"), ("industry_ad_rules.csv", "rule_id")]:
        cols, rows = load_csv(os.path.join(ROOT, fn))
        totals[fn] = (len(rows), len(cols), sum(1 for x in rows if x["verification_status"] == "verified"))
        cb = {r["column"] for r in cb_rows if r["file"] == fn}
        if cb != set(cols): errors.append(f"codebook mismatch {fn}: {cb ^ set(cols)}")
        m = os.path.join(ROOT, "space", fn)
        if not os.path.exists(m) or open(os.path.join(ROOT, fn), "rb").read() != open(m, "rb").read():
            errors.append(f"mirror mismatch space/{fn}")
        seen = set()
        for i, r in enumerate(rows, start=2):
            rid = r[id_col]
            if rid in seen: errors.append(f"{fn} L{i}: duplicate {rid}")
            seen.add(rid)
            if not HTTPS_RE.match(r["source_url"]): errors.append(f"{fn} L{i}: invalid URL {r['source_url']}")
            if not ISO_DATE_RE.match(r["last_checked"]): errors.append(f"{fn} L{i}: invalid date {r['last_checked']}")
            if len(r["summary"]) > 300: errors.append(f"{fn} L{i} ({rid}): summary > 300 chars ({len(r['summary'])})")
            if r["verification_status"] == "unverified" and not r["notes"].strip(): errors.append(f"{fn} L{i}: missing notes")
    for jp in ["metadata.json", "distribution/kaggle/dataset-metadata.json", "distribution/zenodo/zenodo_metadata.json", "blog/jsonld.json"]:
        p = os.path.join(ROOT, jp)
        if os.path.exists(p):
            try: json.load(open(p, encoding="utf-8"))
            except Exception as e: errors.append(f"Invalid JSON {jp}: {e}")
    if errors:
        print("VALIDATION FAILED:\n  - " + "\n  - ".join(errors)); sys.exit(1)
    tr = sum(v[0] for v in totals.values()); tc = sum(v[0]*v[1] for v in totals.values()); tv = sum(v[2] for v in totals.values())
    print(f"VALIDATION PASSED: {tr} records ({tv}/{tr} verified, {tc} cells, {len(cb_rows)} codebook fields) | " + ", ".join(f"{k}={v[0]}" for k, v in totals.items()))

if __name__ == "__main__": main()
