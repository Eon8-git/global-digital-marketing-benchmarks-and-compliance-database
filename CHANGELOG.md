# Changelog

All notable changes to the **Global Digital Marketing Benchmarks & Industry Ad Compliance Database** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this dataset uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html) alongside quarterly release tags (`YYYY-QN`).

## [Unreleased]

### Planned for v1.1.0 (2027-Q1)
- Upgrade the 10 `unverified` empirical benchmark rows to direct annual-edition study URLs.
- Add Hospitality and E-Commerce vertical compliance rules (FTC Fake Reviews Rule, EU Omnibus pricing rules).

## [1.0.0] - 2026-11-25

### Added
- `benchmarks.csv`: 20 published empirical digital marketing benchmark findings across 12 columns (240 cells; 10/20 primary-verified) citing original publishers (Baymard, Unbounce, WordStream, Pew Research, Ahrefs, Semrush, BrightEdge, Rival IQ, Influencer Marketing Hub, HubSpot, Litmus, First Page Sage).
- `industry_ad_rules.csv`: 24 regulated-industry advertising and privacy compliance rules across 13 columns (312 cells; 19/24 primary-verified) covering Healthcare, Real Estate/Housing, Influencer Disclosures, and SaaS/Email Privacy Consent.
- Combined total: 44 records, 552 structured cells, 29/44 primary-verified with zero fabricated averages.
- `codebook.csv` (25 schema definitions), `SOURCES.md`, `CITATION.cff`, `metadata.json`, and full `CC-BY-4.0` `LICENSE`.
- Static 2-tab lookup Space (`space/`), platform cards (`distribution/`), WordPress guide + JSON-LD (`blog/`), and reproducible build/validation scripts (`scripts/`).
