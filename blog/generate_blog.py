#!/usr/bin/env python3
"""Generates blog/article.md and blog/article.html with 100% parity across all records."""
import csv, html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load_csv(n):
    with open(os.path.join(ROOT, n), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
def esc(s): return html.escape(str(s), quote=True)

def main():
    bms, rules = load_csv("benchmarks.csv"), load_csv("industry_ad_rules.csv")
    tot = len(bms) + len(rules)
    ver = sum(1 for r in (bms + rules) if r["verification_status"] == "verified")

    md = [
        "# Global Digital Marketing Benchmarks & Industry Ad Compliance Database (2026 Dataset)\n",
        f"A primary-sourced CC BY 4.0 meta-database combining **{len(bms)} published empirical marketing benchmarks** and **{len(rules)} regulated-industry digital advertising rules** ({tot} total records, {ver}/{tot} primary-verified, see CSVs for check dates), maintained by **EON8 Research Team** (*Research and Development, [EON8](https://www.eon8.com/)*).\n",
        "> **Zero fabricated averages and not legal advice.** Every benchmark cites its original published research study (Baymard, Unbounce, WordStream, Pew Research, Ahrefs, Semrush, BrightEdge, Rival IQ, Influencer Marketing Hub, HubSpot, Litmus, First Page Sage), and every rule links directly to official statutory or platform documentation.\n",
        "## The Short Answer\n",
        "- **AI summaries shift traffic from volume to intent:** Pew Research (July 2025) measured link clicks dropping from 15% to 8% when Google AI Summaries appear, while Semrush reported AI-referred visitors converting 4.4x higher than standard organic traffic.",
        "- **Conversion and paid-search baselines stay demanding:** Global cart abandonment averages 70.19% to 70.22% (Baymard), median landing page conversion sits at 6.6% (Unbounce), and Google Ads averages 6.64% CTR, $5.42 CPC, and $66.69 CPL (WordStream).",
        "- **Regulated verticals require compliance before optimization:** Healthcare (HIPAA tracking restrictions, FDA OPDP, Google Pharma certification), Real Estate (Fair Housing Act, Meta Special Ad Categories), Influencer Disclosures (FTC 16 CFR Part 255, UK ASA, EU AI Act Art. 50), and SaaS privacy consent directly restrict ad targeting and pixels.\n",
        "## Open Data Access\n",
        "- **GitHub Repository:** https://github.com/eon8-data/digital-marketing-benchmarks-compliance-database",
        "- **Hugging Face Dataset:** https://huggingface.co/datasets/EON8-Data/digital-marketing-benchmarks-compliance-database",
        "- **Interactive Lookup App (HF Space):** https://huggingface.co/spaces/EON8-Data/marketing-benchmarks-compliance-lookup",
        "- **Kaggle Dataset:** https://www.kaggle.com/datasets/eon8data/digital-marketing-benchmarks-compliance-database",
        "- **Zenodo Concept DOI:** https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI\n",
        f"## 1. Published Empirical Marketing Benchmarks ({len(bms)} Findings)\n",
        "| ID | Sector / Discipline | Metric | Reported Benchmark | Publisher | Year | Check |",
        "|---|---|---|---|---|---:|---|",
    ]
    for r in bms:
        md.append(f"| {r['benchmark_id']} | {r['discipline_or_industry']} | {r['metric_name']} | **{r['reported_benchmark']}** | [{r['publisher']}]({r['source_url']}) | {r['publication_year']} | {r['verification_status']} |")

    md += [
        "\n## 2. Regulated-Industry Digital Advertising & Compliance Rules (24 Rules)\n",
        "| ID | Sector | Jurisdiction | Regulator / Platform | Rule | Pre-Approval? | Check |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rules:
        md.append(f"| {r['rule_id']} | {r['industry_sector']} | {r['jurisdiction']} | {r['regulator_or_platform']} | [{r['rule_name']}]({r['source_url']}) | {r['preapproval_or_certification_required']} | {r['verification_status']} |")

    md += [
        "\n## Citation & Sources\n",
        "Full list of all benchmark studies and official regulatory portals is available in `SOURCES.md`.\n",
        "> EON8 Research Team (2026). *Global Digital Marketing Benchmarks & Industry Ad Compliance Database* (Version 1.0) [Data set]. EON8. https://doi.org/10.5281/zenodo.PENDING_CONCEPT_DOI\n",
    ]
    open(os.path.join(ROOT, "blog", "article.md"), "w", encoding="utf-8").write("\n".join(md))

    h = [
        "<article class=\"eon8-dataset-guide\">",
        f"<p>Primary-sourced CC BY 4.0 meta-database combining <strong>{len(bms)} published empirical marketing benchmarks</strong> with <strong>{len(rules)} official regulated-industry digital advertising rules</strong> ({tot} records, {ver}/{tot} primary-verified).</p>",
        f"<details open><summary><strong>1. Empirical Marketing Benchmarks ({len(bms)})</strong></summary><table><thead><tr><th>ID</th><th>Sector</th><th>Metric</th><th>Benchmark</th><th>Publisher</th></tr></thead><tbody>"
        + "".join(f"<tr><td>{esc(r['benchmark_id'])}</td><td>{esc(r['discipline_or_industry'])}</td><td>{esc(r['metric_name'])}</td><td><strong>{esc(r['reported_benchmark'])}</strong></td><td><a href=\"{esc(r['source_url'])}\" target=\"_blank\" rel=\"noopener\">{esc(r['publisher'])}</a></td></tr>" for r in bms)
        + "</tbody></table></details>",
        f"<details><summary><strong>2. Regulated-Industry Digital Ad Rules ({len(rules)})</strong></summary><table><thead><tr><th>ID</th><th>Sector</th><th>Jurisdiction</th><th>Rule</th><th>Cert/Approval</th></tr></thead><tbody>"
        + "".join(f"<tr><td>{esc(r['rule_id'])}</td><td>{esc(r['industry_sector'])}</td><td>{esc(r['jurisdiction'])}</td><td><a href=\"{esc(r['source_url'])}\" target=\"_blank\" rel=\"noopener\">{esc(r['rule_name'])}</a></td><td>{esc(r['preapproval_or_certification_required'])}</td></tr>" for r in rules)
        + "</tbody></table></details>",
        "<p><em>Authored by <strong>EON8 Research Team</strong> (Research and Development, <a href=\"https://www.eon8.com/\">EON8</a>) · <a href=\"https://www.eon8.com/\">EON8 Digital Marketing &amp; CRO</a>.</em></p></article>",
    ]
    open(os.path.join(ROOT, "blog", "article.html"), "w", encoding="utf-8").write("\n".join(h))
    print(f"Generated blog/article.md and blog/article.html ({tot} records).")

if __name__ == "__main__": main()
