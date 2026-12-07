# Multi-Platform Launch Checklist: Global Digital Marketing Benchmarks & Industry Ad Compliance Database (v1.0)

Author and affiliation are configured as **EON8 Research Team** (*Research and Development, EON8*) with no ORCID required. Follow this sequence so GitHub, Zenodo, Hugging Face, Kaggle, and WordPress share one Zenodo **Concept DOI**.

```mermaid
flowchart LR
    A["1. Validate Local"] --> B["2. Mint Zenodo Concept DOI"]
    B --> C["3. Sync DOI via Script"]
    C --> D["4. Push GitHub v1.0"]
    D --> E["5. Publish HF + Kaggle"]
    E --> F["6. Publish WordPress + JSON-LD"]
```

## 1. Local Pre-Release Check

- [ ] Run automated validation and JS syntax check:
  ```bash
  python3 scripts/validate.py
  node --check space/app.js
  ```
- [ ] Confirm both CSV tables (`20` benchmarks + `24` industry ad rules; `29/44` verified) and full CC BY 4.0 `LICENSE` pass.

## 2. Mint the Zenodo Concept DOI

- [ ] Upload `benchmarks.csv`, `industry_ad_rules.csv`, `codebook.csv`, `SOURCES.md`, `README.md`, `CHANGELOG.md`, `CITATION.cff`, and `LICENSE` on [zenodo.org](https://zenodo.org/).
- [ ] Apply metadata from `distribution/zenodo/zenodo_metadata.json` (`CC-BY-4.0`, `EON8 Research Team`).
- [ ] Reserve or publish v1.0 and copy the **Concept DOI**.

## 3. Sync Concept DOI and Account Handles

- [ ] Propagate the Concept DOI across all files, rebuild the blog, and re-validate:
  ```bash
  python3 scripts/set_release_info.py \
    --concept-doi "10.5281/zenodo.YOUR_CONCEPT_ID" \
    --github-org "eon8-data" \
    --hf-org "EON8-Data" \
    --kaggle-user "eon8data"
  python3 blog/generate_blog.py
  python3 scripts/validate.py
  ```

## 4. Publish to GitHub

- [ ] Push `main` to `https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database`.
- [ ] Set **Homepage** to `https://www.eon8.com/digital-marketing-benchmarks-compliance-database/` and add topics: `marketing-benchmarks`, `cro`, `healthcare-marketing`, `fair-housing`, `influencer-compliance`, `gdpr`, `open-data`, `dataset`.
- [ ] Verify GitHub shows **License: CC-BY-4.0** and **"Cite this repository"**.
- [ ] Tag and publish GitHub Release `v1.0.0`.

## 5. Publish to Hugging Face and Kaggle

- [ ] **HF Dataset (`EON8-Data/digital-marketing-benchmarks-compliance-database`):** Upload `benchmarks.csv`, `industry_ad_rules.csv`, `codebook.csv`, `SOURCES.md`, `LICENSE`, and `distribution/huggingface/README.md` (as `README.md`). Verify Dataset Viewer loads both configs (`benchmarks` and `industry_ad_rules`).
- [ ] **HF Static Space (`EON8-Data/marketing-benchmarks-compliance-lookup`):** Upload all files inside `space/`.
- [ ] **Kaggle (`eon8data/digital-marketing-benchmarks-compliance-database`):** Upload both CSVs, `codebook.csv`, `SOURCES.md`, `LICENSE`, and `distribution/kaggle/dataset-metadata.json`.

## 6. Publish Canonical WordPress Guide

- [ ] Publish `blog/article.html` at `https://www.eon8.com/digital-marketing-benchmarks-compliance-database/`.
- [ ] Embed the Hugging Face Space iframe, inject `blog/jsonld.json` into `<head>`, and validate in Google Rich Results Test.
- [ ] Cross-link with EON8's Healthcare, Real Estate, Influencer (`https://www.eon8.com/influencer-marketing-agency/`), and CRO service pages.

## Troubleshooting

| Issue | Cause | Fix |
|---|---|---|
| Secondary benchmark challenged by reader | Reader did not check `verification_status` | Point to `verification_status` (`unverified` rows cite publisher homepages and await direct annual-edition URLs in v1.1) |
| Space CSV mirrors out of date | CSV edited without rebuilding `space/` | Re-run `python3 scripts/build_datasets.py && python3 scripts/validate.py` |
| Kaggle upload fails JSON validation | `id` slug mismatch with account handle | Pass `--kaggle-user` to `scripts/set_release_info.py` before uploading |
