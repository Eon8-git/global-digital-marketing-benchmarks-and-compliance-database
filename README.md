<a id="readme-top"></a>

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![License][license-shield]][license-url]
[![Zenodo DOI][doi-shield]][doi-url]

<br />
<div align="center">
  <a href="https://www.eon8.com/digital-marketing-benchmarks-compliance-database/">
    <img src="https://www.eon8.com/wp-content/uploads/2021/03/eon_logo-1.png" alt="EON8 Logo" width="210">
  </a>

  <h3 align="center">Global Digital Marketing Benchmarks &amp; Industry Ad Compliance Database</h3>

  <p align="center">
    Primary-sourced meta-database pairing 21 published empirical marketing benchmarks with 24 official regulated-industry digital ad rules across Healthcare, Real Estate, Influencer Marketing, and Privacy Consent.
    <br />
    <a href="./SOURCES.md"><strong>Explore the official benchmark &amp; legal sources »</strong></a>
    <br />
    <br />
    <a href="https://huggingface.co/spaces/EON8-Data/marketing-benchmarks-compliance-lookup">Interactive Demo</a>
    &middot;
    <a href="https://www.eon8.com/digital-marketing-benchmarks-compliance-database/">Full Report</a>
    &middot;
    <a href="https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database/issues/new?labels=bug">Report Data Error</a>
    &middot;
    <a href="https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database/issues/new?labels=enhancement">Suggest Benchmark</a>
  </p>
</div>

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#coverage-and-verification">Coverage and Verification</a></li>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation-and-validation">Installation and Validation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license-and-citation">License and Citation</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

## About The Project

> **Zero fabricated averages and not legal advice.** Maintained by **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)). Every benchmark cites its original published research study, and every compliance rule links to official regulatory or platform documentation.

Performance benchmarks without compliance context mislead agencies working in regulated verticals. This repository connects **two structured CSV tables** (**45 total records**, **564 structured cells**, **30/45 primary-verified** with per-record check dates):

1. **`benchmarks.csv` (21 cited empirical findings, 12 columns):** Published conversion, CTR, engagement, cart abandonment, newsletter sponsorship pricing, and AI search click benchmarks across CRO, Paid Search, SEO/AI Search, Social Media, Influencer Marketing, Email, Healthcare, Real Estate, and SaaS (Baymard Institute, Unbounce, WordStream, Pew Research, Ahrefs, Semrush, BrightEdge, Rival IQ, Influencer Marketing Hub, HubSpot, Litmus, First Page Sage).
2. **`industry_ad_rules.csv` (24 regulated-industry ad rules, 13 columns):** Statutory and platform compliance rules governing Healthcare (HIPAA tracking limits, LegitScript/Google Pharma, FDA, UK MHRA), Real Estate (US Fair Housing Act, Meta Special Ad Categories), Influencer Disclosures (FTC 16 CFR Part 255, UK ASA/CAP, France Loi 2023-451, India ASCI, Japan stealth-marketing ban), and SaaS/Email Privacy Consent (CAN-SPAM, GDPR/ePrivacy, CASL, PECR).

### Coverage and Verification

| Table | Records | Columns | Data Points (Cells) | Primary-Verified |
|---|---:|---:|---:|---:|
| `benchmarks.csv` | 21 | 12 | 252 | 11 / 21 (52.4%) |
| `industry_ad_rules.csv` | 24 | 13 | 312 | 19 / 24 (79%) |
| **Total** | **45** | **25 schema fields** | **564** | **30 / 45 (66.7%)** |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With

* [![Python][Python-badge]][Python-url]
* [![Vanilla JS][JS-badge]][JS-url]
* [![Hugging Face][HF-badge]][HF-url]
* [![Kaggle][Kaggle-badge]][Kaggle-url]
* [![Zenodo][Zenodo-badge]][doi-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Getting Started

### Prerequisites

* Python 3.9+ (standard library only for validation and build scripts)
* Optional: `pandas` or Hugging Face `datasets`

### Installation and Validation

1. Clone the repository:
   ```bash
   git clone https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database.git
   cd digital-marketing-benchmarks-compliance-database
   ```
2. Run automated schema, URL, codebook, and `space/` mirror checks:
   ```bash
   python3 scripts/validate.py
   ```
3. Launch the 2-tab interactive explorer locally:
   ```bash
   python3 -m http.server 8080 --directory space
   ```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Usage

### Query Benchmarks and Vertical Compliance Rules in `pandas`

```python
import pandas as pd

benchmarks = pd.read_csv("benchmarks.csv")
rules = pd.read_csv("industry_ad_rules.csv")

# Filter primary-verified regulated-industry compliance rules
verified_rules = rules[rules["verification_status"] == "verified"]
print(verified_rules[["rule_id", "industry_sector", "jurisdiction", "regulator_or_platform", "rule_name"]])
```

### Load from Hugging Face `datasets`

```python
from datasets import load_dataset

benchmarks = load_dataset("EON8-Data/digital-marketing-benchmarks-compliance-database", name="benchmarks")
rules = load_dataset("EON8-Data/digital-marketing-benchmarks-compliance-database", name="industry_ad_rules")
```

_For multi-platform publishing steps, see [LAUNCH_CHECKLIST.md](./LAUNCH_CHECKLIST.md)._

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Roadmap

- [x] Publish v1.0 combining 20 empirical benchmarks and 24 regulated-industry ad rules (44 records, 552 cells)
- [x] Ship static 2-tab lookup Space (`space/`) and WordPress guide (`blog/`)
- [ ] v1.1 (2027-Q1): Upgrade remaining 10 `unverified` benchmark rows to direct annual-edition study permalinks
- [ ] v1.1 (2027-Q1): Add Hospitality and E-Commerce vertical ad compliance rules (FTC Fake Reviews Rule, EU Omnibus Directive pricing transparency)

See the [open issues](https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database/issues) for tracked updates.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contributing

1. Fork the repository.
2. Create a branch (`git checkout -b feat/add-2027-benchmark`).
3. Update `scripts/build_datasets.py` and `SOURCES.md`, then run `python3 scripts/build_datasets.py && python3 blog/generate_blog.py && python3 scripts/validate.py`.
4. Commit your changes and open a Pull Request citing the original published study or regulator URL.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## License and Citation

Distributed under the **Creative Commons Attribution 4.0 International (`CC-BY-4.0`)** license. See [LICENSE](./LICENSE) for full legalcode.

> EON8 Research Team (2026). *Global Digital Marketing Benchmarks & Industry Ad Compliance Database* (Version 1.0) [Data set]. EON8. https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI

```bibtex
@dataset{eon8_2026_marketing_benchmarks_compliance,
  author    = {{EON8 Research Team}},
  title     = {Global Digital Marketing Benchmarks \& Industry Ad Compliance Database},
  year      = {2026},
  version   = {1.0},
  publisher = {EON8},
  doi       = {10.5281/zenodo.PENDING_CONCEPT_DOI},
  url       = {https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI},
  note      = {Landing page: https://www.eon8.com/digital-marketing-benchmarks-compliance-database/}
}
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contact

**EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/))

* Email: `sales@eonsofttech.in`
* Canonical Guide: [https://www.eon8.com/digital-marketing-benchmarks-compliance-database/](https://www.eon8.com/digital-marketing-benchmarks-compliance-database/)
* EON8 Services: [Digital Marketing & CRO](https://www.eon8.com/) &middot; [Influencer Marketing Agency](https://www.eon8.com/influencer-marketing-agency/) &middot; [ChatGPT Ads Agency](https://www.eon8.com/chatgpt-ads-agency/)
* Repository: [https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database](https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Acknowledgments

* Empirical benchmark publishers: Baymard Institute, Unbounce, WordStream, Pew Research Center, Ahrefs, Semrush, BrightEdge, Rival IQ, Influencer Marketing Hub, HubSpot, Litmus, and First Page Sage
* Regulatory and platform policy sources cataloged in [SOURCES.md](./SOURCES.md)
* [Best-README-Template](https://github.com/othneildrew/Best-README-Template)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
[contributors-shield]: https://img.shields.io/github/contributors/eon8-data/digital-marketing-benchmarks-compliance-database.svg?style=for-the-badge
[contributors-url]: https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/eon8-data/digital-marketing-benchmarks-compliance-database.svg?style=for-the-badge
[forks-url]: https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database/network/members
[stars-shield]: https://img.shields.io/github/stars/eon8-data/digital-marketing-benchmarks-compliance-database.svg?style=for-the-badge
[stars-url]: https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database/stargazers
[issues-shield]: https://img.shields.io/github/issues/eon8-data/digital-marketing-benchmarks-compliance-database.svg?style=for-the-badge
[issues-url]: https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database/issues
[license-shield]: https://img.shields.io/badge/License-CC_BY_4.0-13805c?style=for-the-badge
[license-url]: ./LICENSE
[doi-shield]: https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.PENDING__CONCEPT__DOI-174ce9?style=for-the-badge
[doi-url]: https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI
[Python-badge]: https://img.shields.io/badge/Python_3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white
[Python-url]: https://www.python.org/
[JS-badge]: https://img.shields.io/badge/Vanilla_JS-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black
[JS-url]: https://developer.mozilla.org/en-US/docs/Web/JavaScript
[HF-badge]: https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black
[HF-url]: https://huggingface.co/datasets/EON8-Data/digital-marketing-benchmarks-compliance-database
[Kaggle-badge]: https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white
[Kaggle-url]: https://www.kaggle.com/datasets/eon8data/digital-marketing-benchmarks-compliance-database
[Zenodo-badge]: https://img.shields.io/badge/Zenodo-024DAD?style=for-the-badge&logo=zenodo&logoColor=white
