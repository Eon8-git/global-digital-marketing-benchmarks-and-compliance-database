#!/usr/bin/env python3
"""Propagates Zenodo Concept DOI and platform slugs consistently across all files."""
import argparse, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGETS = [
    "README.md", "CITATION.cff", "metadata.json",
    "distribution/huggingface/README.md", "distribution/kaggle/dataset-metadata.json",
    "distribution/zenodo/zenodo_metadata.json", "space/index.html", "space/README.md",
    "blog/article.md", "blog/article.html", "blog/jsonld.json",
]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--concept-doi"); p.add_argument("--github-org"); p.add_argument("--hf-org"); p.add_argument("--kaggle-user")
    args = p.parse_args()
    reps = []
    if args.concept_doi: reps.append(("10.5281/zenodo.PENDING_CONCEPT_DOI", args.concept_doi.replace("https://doi.org/", "").strip()))
    if args.github_org: reps.append(("eon8-data", args.github_org.strip()))
    if args.hf_org: reps.append(("EON8-Data", args.hf_org.strip()))
    if args.kaggle_user: reps.append(("eon8data", args.kaggle_user.strip()))
    changed = []
    for rel in TARGETS:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path): continue
        old = open(path, encoding="utf-8").read(); new = old
        for a, b in reps: new = new.replace(a, b)
        if new != old: open(path, "w", encoding="utf-8").write(new); changed.append(rel)
    print(f"Updated {len(changed)} files: {', '.join(changed)}")

if __name__ == "__main__": main()
