---
license: cc-by-4.0
task_categories:
  - tabular-classification
  - question-answering
language:
  - en
pretty_name: Global Digital Marketing Benchmarks & Industry Ad Compliance Database
size_categories:
  - n<1K
tags:
  - tabular
  - marketing
  - benchmarks
  - cro
  - healthcare
  - real-estate
  - compliance
  - influencer-marketing
  - eon8
configs:
  - config_name: benchmarks
    default: true
    data_files:
      - split: train
        path: benchmarks.csv
  - config_name: industry_ad_rules
    data_files:
      - split: train
        path: industry_ad_rules.csv
---

# Global Digital Marketing Benchmarks & Industry Ad Compliance Database

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-13805c.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/Release-v1.0_(2026--Q4)-102044.svg)](https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database)
[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.PENDING__CONCEPT__DOI-174ce9.svg)](https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI)

> **Zero fabricated averages and not legal advice.** Maintained by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)). Every benchmark cites its original published research study, and every compliance rule links to official statutory or platform documentation.

## Dataset Summary

Two linked CSV tables (**45 records**, **564 structured cells**, **30/45 primary-verified**, per-row check dates) pairing empirical channel performance benchmarks with regulated-industry ad compliance obligations:

- **`benchmarks` (`benchmarks.csv`, 21 rows, 12 columns):** Published conversion, CTR, engagement, cart abandonment, and AI search click benchmarks across CRO, Paid Search, SEO/AI Search, Social Media, Influencer Marketing, Email, Healthcare, Real Estate, and SaaS (Baymard, Unbounce, WordStream, Pew Research, Ahrefs, Semrush, BrightEdge, Rival IQ, Influencer Marketing Hub, HubSpot, Litmus, First Page Sage).
- **`industry_ad_rules` (`industry_ad_rules.csv`, 24 rows, 13 columns):** Statutory and platform compliance rules governing Healthcare (FDA OPDP, HIPAA tracking limits, Google Pharma/LegitScript), Real Estate (Fair Housing Act, Meta Special Ad Categories), Influencer Disclosures (FTC 16 CFR Part 255, UK ASA/CAP, France Loi 2023-451, India ASCI, Japan stealth-marketing ban), and SaaS/Email Privacy Consent (GDPR, CCPA/CPRA, DPDP, ePrivacy).

## Quickstart

### Load with Hugging Face `datasets`

```python
from datasets import load_dataset

benchmarks = load_dataset("EON8-Data/digital-marketing-benchmarks-compliance-database", "benchmarks", split="train")
rules = load_dataset("EON8-Data/digital-marketing-benchmarks-compliance-database", "industry_ad_rules", split="train")
```

### Filter Primary-Verified Industry Rules with `pandas`

```python
import pandas as pd

df_rules = pd.read_csv("hf://datasets/EON8-Data/digital-marketing-benchmarks-compliance-database/industry_ad_rules.csv")
verified = df_rules[df_rules["verification_status"] == "verified"]
print(verified[["rule_id", "industry_sector", "jurisdiction", "regulator_or_platform", "rule_name"]])
```

## Dataset Structure & Coverage (v1.0)

| Config | File | Rows | Columns | Cells | Primary-Verified |
|---|---|---:|---:|---:|---:|
| `benchmarks` (default) | `benchmarks.csv` | 21 | 12 | 252 | 11 / 21 (52.4%) |
| `industry_ad_rules` | `industry_ad_rules.csv` | 24 | 13 | 312 | 19 / 24 (79%) |
| **Total** | **2 CSV tables** | **45** | **25 fields** | **564** | **30 / 45 (66.7%)** |

Schema definitions live in `codebook.csv`, and all study and regulator URLs are indexed in `SOURCES.md`.

## Verification & Epistemic Policy

- `verified` (`30/45` rows): Checked directly against the original published benchmark page or official statutory/platform policy URL on each row’s check date.
- `unverified` (`15/45` rows): Retained with official publisher or regulator portal URLs while direct annual-edition study permalinks and local-language decrees await v1.1 primary audit.

## Cross-Platform Access

- **Canonical Report:** [https://www.eon8.com/digital-marketing-benchmarks-compliance-database/](https://www.eon8.com/digital-marketing-benchmarks-compliance-database/)
- **Interactive Lookup App (HF Space):** [https://huggingface.co/spaces/EON8-Data/marketing-benchmarks-compliance-lookup](https://huggingface.co/spaces/EON8-Data/marketing-benchmarks-compliance-lookup)
- **GitHub Repository:** [https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database](https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database)
- **Kaggle Dataset:** [https://www.kaggle.com/datasets/eon8data/digital-marketing-benchmarks-compliance-database](https://www.kaggle.com/datasets/eon8data/digital-marketing-benchmarks-compliance-database)
- **Zenodo Concept DOI:** [https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI](https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI)

## Citation

> EON8 Research Team (2026). *Global Digital Marketing Benchmarks & Industry Ad Compliance Database* (Version 1.0) [Data set]. EON8. https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI

```bibtex
@dataset{eon8_2026_marketing_benchmarks_compliance,
  author    = {{EON8 Research Team}},
  title     = {Global Digital Marketing Benchmarks \& Industry Ad Compliance Database},
  year      = {2026},
  version   = {1.0},
  publisher = {EON8},
  doi       = {10.5281/zenodo.PENDING_CONCEPT_DOI},
  url       = {https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI}
}
```

## Maintainer & Contact

Maintained by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)). Benchmark updates and corrections: `sales@eonsofttech.in`. Related services: [EON8 Digital Marketing](https://www.eon8.com/) and [Influencer Marketing Agency](https://www.eon8.com/influencer-marketing-agency/).
