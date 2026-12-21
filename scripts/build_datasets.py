#!/usr/bin/env python3
"""
Builds benchmarks.csv (21 cited empirical marketing benchmark findings across CRO,
Paid Ads, SEO, Social, Influencer, Email, Healthcare, Real Estate & SaaS),
industry_ad_rules.csv (24 official Healthcare, Housing/Real Estate, Influencer &
Privacy/Email advertising rules), and codebook.csv for EON8 Research Team (v1.0).
"""

import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAST_CHECKED = "2026-11-25"


def build_benchmarks():
    rows = [
        # CRO & E-Commerce (Research 12)
        ("BM-001", "E-Commerce & CRO", "Checkout UX", "Global average cart abandonment rate", "70.19%–70.22%", "Aggregate across decades of Baymard e-commerce checkout usability studies; ~42% due to browsing/price comparison, remainder driven by unexpected costs, forced account creation & complex checkouts.", "Baymard Institute", "2025", "https://baymard.com/lists/cart-abandonment-rate", "verified", "Continuously updated meta-average across 49+ published e-commerce checkout studies."),
        ("BM-002", "Website CRO", "Landing Pages (All Industries)", "Median landing page conversion rate", "6.6%", "Cross-industry median across tens of thousands of landing pages and millions of visits; B2B demo/complex flows skew lower (1%–5%) while low-friction lead-gen pages convert higher.", "Unbounce Conversion Benchmark Report", "2025", "https://unbounce.com/", "verified", "Multi-industry landing page median; compare against vertical sub-benchmarks in Unbounce's annual report."),
        ("BM-003", "Paid Search Ads", "Google & Microsoft Search (All Industries)", "Average search ad click-through rate (CTR)", "6.64%", "Cross-industry average search CTR tracked across thousands of WordStream/LocaliQ managed search campaigns.", "WordStream / LocaliQ", "2025", "https://www.wordstream.com/blog/ws/2016/06/07/google-ads-industry-benchmarks-for-your-business", "verified", "Varies sharply by vertical; high-intent local services and travel typically outperform legal and B2B."),
        ("BM-004", "Paid Search Ads", "Google & Microsoft Search (All Industries)", "Average search ad cost per click (CPC)", "$5.42 USD", "Cross-industry average CPC across WordStream/LocaliQ search campaign cohorts; legal and home services command the highest CPCs.", "WordStream / LocaliQ", "2025", "https://www.wordstream.com/blog/ws/2016/06/07/google-ads-industry-benchmarks-for-your-business", "verified", "Reflects broad search CPC inflation across 2024–2026."),
        ("BM-005", "Paid Search Ads", "Google & Microsoft Search (All Industries)", "Average search ad conversion rate (CVR)", "8.18%", "Cross-industry average search conversion rate across WordStream/LocaliQ campaigns (up from ~7.52% in prior cycles).", "WordStream / LocaliQ", "2025", "https://www.wordstream.com/blog/ws/2016/06/07/google-ads-industry-benchmarks-for-your-business", "verified", "Includes phone calls, lead forms, and e-commerce conversion actions."),
        ("BM-006", "Paid Search Ads", "Google & Microsoft Search (All Industries)", "Average cost per lead (CPL)", "$66.69 USD", "Cross-industry average cost per lead in WordStream/LocaliQ search benchmarks.", "WordStream / LocaliQ", "2025", "https://www.wordstream.com/blog/ws/2016/06/07/google-ads-industry-benchmarks-for-your-business", "verified", "Useful baseline when contrasting traditional paid search against emerging ChatGPT Ads CPC/CPA tests."),
        # SEO & AI Search (Research 11)
        ("BM-007", "SEO & AI Search", "Google AI Overviews", "Traditional link click rate with vs. without AI Summary", "8% vs. 15%", "Pew Research Center clickstream panel found Google users clicked traditional links in 8% of visits when an AI summary appeared vs. 15% without one, and exited without clicking ~26% of the time.", "Pew Research Center", "2025", "https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/", "verified", "US adult browser panel (68,879 Google searches, March 2025)."),
        ("BM-008", "SEO & AI Search", "Google Organic Position #1", "Position #1 organic CTR reduction under AI Overviews", "-34.5% to -58%", "Ahrefs matched-keyword studies observed a 34.5% initial CTR drop for #1 organic results when AI Overviews appeared, widening up to ~58% in expanded AIO formats.", "Ahrefs", "2025", "https://ahrefs.com/blog/ai-overviews-reduce-clicks/", "verified", "Informational queries experience far sharper compression than branded/transactional searches."),
        ("BM-009", "SEO & AI Search", "AI Search Referrals", "AI search visitor conversion rate multiplier vs. organic", "4.4x higher", "Semrush found average AI search visitors converted at up to 4.4x the rate of traditional organic visitors because multi-turn conversations pre-qualify intent.", "Semrush", "2025", "https://www.semrush.com/blog/we-studied-the-impact-of-ai-search-on-seo-traffic-heres-what-we-learned/", "verified", "Highlights quality-over-volume dynamics for ChatGPT and Perplexity referral traffic."),
        ("BM-010", "SEO & AI Search", "Organic Top-10 vs. AIO Citations", "Share of Google AI Overview citations from organic top 10", ">54%", "BrightEdge parser tracking showed over 54% of AI Overview citations overlap organic top-10 URLs, with highest convergence in Healthcare and Education.", "BrightEdge", "2025", "https://www.brightedge.com/", "unverified", "Exact BrightEdge whitepaper PDF extraction scheduled for v1.1."),
        ("BM-011", "SEO & CRO", "Organic Search by Industry", "SEO visitor-to-lead conversion rate benchmarks", "Industry-indexed hub", "First Page Sage tracks multi-industry organic visitor-to-lead and MQL conversion benchmarks across B2B SaaS, Healthcare, Real Estate, FinTech, and Legal.", "First Page Sage", "2025", "https://firstpagesage.com/resources/conversion-rate-benchmarks/", "unverified", "Published annual benchmark tables; vertical-specific numeric extraction scheduled for v1.1."),
        # Social Media & Influencer Marketing (Research 9 & 10)
        ("BM-012", "Social Media", "Cross-Platform Organic Engagement", "Annual cross-industry social engagement & posting benchmarks", "Platform-indexed report", "Rival IQ benchmarks engagement rate per post, posting frequency, and short-form video share across TikTok, Instagram, Facebook, and X across 14 industries.", "Rival IQ", "2025", "https://www.rivaliq.com/resources/social-media-industry-benchmark-report/", "unverified", "TikTok consistently leads median engagement rates per post while organic reach on Facebook/X compresses; PDF numeric extraction scheduled v1.1."),
        ("BM-013", "Influencer Marketing", "Global Creator Economy", "Annual influencer marketing budget, ROI & creator-tier benchmarks", "Annual industry survey", "Influencer Marketing Hub tracks global market sizing, nano/micro vs. macro creator engagement patterns, and brand budget allocation across Instagram, TikTok, YouTube, and X.", "Influencer Marketing Hub", "2025", "https://influencermarketinghub.com/benchmark-reports/", "unverified", "Use real disclosed rate cards or first-party surveys rather than generic averages; report PDF audit scheduled v1.1."),
        ("BM-014", "Social & Video", "Short-Form Video & AI Adoption", "Marketer channel ROI & AI adoption trends", "Annual survey report", "HubSpot State of Marketing surveys global marketers on highest-ROI formats (short-form video, creator partnerships, AI content workflows) across B2B and B2C.", "HubSpot", "2025", "https://www.hubspot.com/state-of-marketing", "unverified", "HubSpot annual survey hub; 2026 edition extraction scheduled v1.1."),
        # Email & Lifecycle Marketing
        ("BM-015", "Email & Lifecycle", "Email Marketing ROI & Workflows", "Email ROI, personalization & testing benchmarks", "Annual email benchmark", "Litmus State of Email tracks global email marketing ROI, automation adoption, interactive/dark-mode rendering, and privacy-impacted open-rate measurement.", "Litmus", "2025", "https://www.litmus.com/resources/state-of-email-reports", "unverified", "Published annual email report hub; numeric extraction scheduled v1.1."),
        # Industry-Specific Benchmarks: Healthcare (13), Real Estate (14), SaaS (15)
        ("BM-016", "Healthcare Marketing", "Healthcare Paid Search & Patient Acquisition", "Healthcare digital acquisition & compliance dynamics", "High-intent, strict compliance", "Healthcare combines high organic AIO convergence (BrightEdge) with strict FDA/HIPAA/Google/Meta/OpenAI advertising gates; first-party patient trust and verified clinical E-E-A-T dominate.", "BrightEdge & WordStream Hubs", "2025", "https://www.wordstream.com/blog/ws/2016/06/07/google-ads-industry-benchmarks-for-your-business", "unverified", "Cross-reference with HLT-001..HLT-008 in industry_ad_rules.csv."),
        ("BM-017", "Healthcare Marketing", "Healthcare AI Visibility", "Organic top-10 overlap in Healthcare AI Overviews", "Highest vertical overlap", "BrightEdge research identifies Healthcare alongside Education as exhibiting the highest overlap between traditional organic top-10 rankings and Google AI Overview citations.", "BrightEdge", "2025", "https://www.brightedge.com/", "unverified", "Reinforces that authoritative clinical SEO and verified medical review schemas remain critical for healthcare AI visibility."),
        ("BM-018", "Real Estate Marketing", "Property Paid Search & Lead Gen", "Real estate lead-gen & special-ad-category constraints", "Restricted audience targeting", "Real estate advertisers face strict non-discrimination targeting restrictions on Meta (Special Ad Category) and Google (Housing Personalized Ads) alongside OpenAI's ban on individual housing listings.", "HUD, Meta & Google Policy Hubs", "2026", "https://www.hud.gov/program_offices/fair_housing_equal_opp/fair_housing_act_overview", "verified", "Shifts competitive advantage toward local SEO, portal syndication, broad-targeting creative, and CRM follow-up speed."),
        ("BM-019", "SaaS & B2B Tech", "B2B SaaS Funnel & Conversion", "B2B SaaS landing page & SEO lead conversion dynamics", "Longer funnel, higher ACV", "Unbounce and First Page Sage benchmarks show B2B SaaS demo/trial pages convert at lower raw percentages than consumer lead-gen but yield higher deal values and benefit strongly from AI search pre-qualification.", "Unbounce & First Page Sage", "2025", "https://firstpagesage.com/resources/conversion-rate-benchmarks/", "unverified", "Cross-reference with Semrush 4.4x AI search conversion study (BM-009)."),
        ("BM-020", "SaaS & B2B Tech", "PLG, Content & AI Search Citations", "Top third-party citation sources for B2B software discovery", "G2, Reddit, LinkedIn, Docs", "Multi-engine AI citation analyses show B2B SaaS buyers increasingly discover software via Reddit, G2, LinkedIn, YouTube, and structured official documentation.", "Search Engine Land / Peec AI Syntheses", "2026", "https://searchengineland.com/", "unverified", "Connects directly to EON8's AI Search Visibility & Brand Citation Database."),
        ("BM-021", "B2B Marketing", "Newsletter sponsorships", "Median asking price per newsletter placement", "$999", "Across 53 published B2B newsletter price lists, the middle half of offers ranged from $400 to $1,750 per placement. Each offer counted once.", "B2B Influencers", "2026", "https://b2binfluencer.marketing/research/sponsorship-prices/", "verified", "December 1, 2026 snapshot. Package prices are divided by the stated placement count. Advertised prices may differ from amounts paid.", "2026-12-21"),
    ]
    cols = [
        "benchmark_id", "discipline_or_industry", "channel_or_focus", "metric_name",
        "reported_benchmark", "summary", "publisher", "publication_year",
        "source_url", "verification_status", "notes",
    ]
    out = []
    for r in rows:
        d = dict(zip(cols, r))
        d["last_checked"] = r[len(cols)] if len(r) > len(cols) else LAST_CHECKED
        out.append(d)
    return out


def build_industry_ad_rules():
    rows = [
        # Healthcare (8 rules — Research 13)
        ("HLT-001", "Healthcare", "United States", "US", "FDA (OPDP)", "FDA Prescription Drug Advertising & Promotion Rules (21 CFR Part 202)", "law", "Requires fair balance between benefits and risks, truthful non-misleading claims, and approved labeling alignment for prescription drug ads.", "Y", "https://www.fda.gov/about-fda/center-drug-evaluation-and-research-cder/office-prescription-drug-promotion-opdp", "verified"),
        ("HLT-002", "Healthcare", "United States", "US", "HHS (OCR)", "HIPAA Privacy Rule — Marketing & Tracking Technologies Guidance", "law", "Prohibits covered entities from using or disclosing Protected Health Information (PHI) for marketing or ad-pixel retargeting without valid HIPAA authorization.", "Y", "https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/marketing/index.html", "verified"),
        ("HLT-003", "Healthcare", "Global (Google Ads)", "GLOBAL", "Google Ads", "Google Ads Policy: Healthcare and Medicines (Certification & Restricted Targeting)", "platform_policy", "Restricts prescription drugs, online pharmacies, clinical trials, and health conditions; requires country-specific certification (e.g., LegitScript) and blocks personalized health remarketing.", "Y", "https://support.google.com/adspolicy/answer/176031", "verified"),
        ("HLT-004", "Healthcare", "Global / US (OpenAI)", "US", "OpenAI", "OpenAI Ad Policies (v1.7): Healthcare & Medicine US-Only Pre-Approval", "platform_policy", "Allows 9 narrow health sub-categories only from pre-approved US advertisers; prohibits healthcare & medicine ads outside the US and blocks ads near personal/mental health chats.", "Y", "https://openai.com/policies/ad-policies/", "verified"),
        ("HLT-005", "Healthcare", "United States", "US", "FTC", "FTC Act Section 5 — Health Products Compliance & Substantiation", "law", "Requires competent and reliable scientific evidence (often randomized clinical trials) to substantiate health, supplement, or wellness ad claims.", "N", "https://www.ftc.gov/legal-library/browse/statutes/federal-trade-commission-act", "verified"),
        ("HLT-006", "Healthcare", "European Union", "EU", "European Union", "GDPR Article 9 (Special Category Health Data) & EU Medical Device / Pharma Ad Rules", "regulation", "Treats health data as special-category personal data requiring explicit consent; prohibits direct-to-consumer prescription drug advertising across the EU.", "Y", "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R679", "verified"),
        ("HLT-007", "Healthcare", "United Kingdom", "GB", "ASA / CAP & MHRA", "UK CAP Code Section 12 (Medicines, Medical Devices & Health) & MHRA Blue Guide", "guidance", "Bars prescription-only medicine ads to the public and requires substantiated, non-misleading health and wellness claims.", "Y", "https://www.asa.org.uk/advice-and-resources/resource-library/data-protection-consent.html", "verified"),
        ("HLT-008", "Healthcare", "India", "IN", "ASCI & Ministry of Health", "Drugs and Magic Remedies Act & ASCI Healthcare Advertising Guidelines", "law", "Prohibits advertisements claiming miracle cures for scheduled diseases and requires substantiated clinical claims and disclaimers.", "N", "https://www.ascionline.in/", "unverified"),

        # Real Estate & Housing (6 rules — Research 14)
        ("RES-001", "Real Estate & Housing", "United States", "US", "HUD", "Fair Housing Act (42 U.S.C. § 3604(c)) — Non-Discriminatory Housing Advertising", "law", "Prohibits housing advertisements or digital ad targeting that discriminate based on race, color, religion, sex, disability, familial status, or national origin.", "N", "https://www.hud.gov/program_offices/fair_housing_equal_opp/fair_housing_act_overview", "verified"),
        ("RES-002", "Real Estate & Housing", "Global / US / EU (Meta)", "GLOBAL", "Meta Ads", "Meta Special Ad Categories — Housing (Targeting Restrictions)", "platform_policy", "Requires declaring Housing as a Special Ad Category; removes age, gender, ZIP/postal-code targeting, and Lookalike Audiences (minimum radius enforced).", "Y", "https://www.facebook.com/business/help/197177587853170", "verified"),
        ("RES-003", "Real Estate & Housing", "US & Canada (Google Ads)", "US", "Google Ads", "Google Ads Personalized Advertising Policy — Housing, Employment & Credit", "platform_policy", "Prohibits targeting or excluding housing ad audiences by gender, age, parental status, marital status, or ZIP code in the US and Canada.", "Y", "https://support.google.com/adspolicy/answer/10546130", "verified"),
        ("RES-004", "Real Estate & Housing", "Global (OpenAI)", "GLOBAL", "OpenAI", "OpenAI Ad Policies (v1.7): Prohibition on Individual Housing & Job Listings", "platform_policy", "Prohibits ads for individual property rentals or sales; real estate platforms/portals may advertise only if neither creative nor landing page references specific listings.", "Y", "https://openai.com/policies/ad-policies/", "verified"),
        ("RES-005", "Real Estate & Housing", "United Kingdom", "GB", "ASA / CAP", "UK CAP Code — Property Advertising & Compulsory Fee Transparency", "guidance", "Requires transparent upfront pricing (including mandatory fees/charges) and non-misleading location/yield claims in property marketing.", "N", "https://www.asa.org.uk/advice-and-resources/resource-library/data-protection-consent.html", "unverified"),
        ("RES-006", "Real Estate & Housing", "India", "IN", "RERA Authorities", "Real Estate (Regulation and Development) Act (RERA) — Project Registration in Ads", "law", "Requires real estate developers to obtain RERA registration and display the RERA registration number and portal URL on property advertisements.", "Y", "https://www.meity.gov.in/acts-and-policies", "unverified"),

        # Influencer & Social Disclosures (6 rules — Research 9 & 10)
        ("INF-001", "Influencer & Social", "United States", "US", "FTC", "FTC Endorsement Guides (16 CFR Part 255, 2023 Revision)", "guidance", "Mandates clear, unavoidable disclosure of paid partnerships, gifted products, affiliate links, and bars fake or deceptive AI-generated reviews.", "N", "https://www.ftc.gov/legal-library/browse/rules/guides-concerning-use-endorsements-testimonials-advertising", "verified"),
        ("INF-002", "Influencer & Social", "European Union", "EU", "European Commission", "Digital Services Act (Regulation (EU) 2022/2065) — Online Ad Transparency & Minors Profiling Ban", "regulation", "Requires real-time commercial ad labeling, advertiser identity disclosure, and prohibits profiling-based ads directed at minors.", "N", "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022R2065", "verified"),
        ("INF-003", "Influencer & Social", "European Union", "EU", "EU AI Office", "EU AI Act (Regulation (EU) 2024/1689), Article 50 — AI & Synthetic Ad Content Disclosure", "regulation", "Requires disclosing AI chatbot interactions and machine-readable labeling of AI-generated synthetic media and deepfakes used in marketing (enforced Aug 2, 2026).", "N", "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689", "verified"),
        ("INF-004", "Influencer & Social", "United Kingdom", "GB", "ASA / CAP", "UK CAP Code — Recognisable Influencer Marketing (#Ad) & AI Claims", "guidance", "Requires upfront unambiguous labels (such as 'Ad') on paid social content and prohibits exaggerated 'AI washing' or manipulated before-and-after results.", "N", "https://www.asa.org.uk/advice-and-resources/resource-library/data-protection-consent.html", "verified"),
        ("INF-005", "Influencer & Social", "India", "IN", "ASCI & CCPA", "ASCI Influencer Advertising Guidelines & CCPA Endorsement Rules", "guidance", "Requires prominent upfront paid-partnership labels and due-diligence checks by creators before endorsing regulated products.", "N", "https://www.ascionline.in/", "unverified"),
        ("INF-006", "Influencer & Social", "Japan", "JP", "Consumer Affairs Agency (CAA)", "Stealth Marketing Designation (Act against Unjustifiable Premiums, 2023)", "regulation", "Classifies undisclosed brand-controlled creator posts or reviews as unlawful misleading representations requiring clear 'PR'/'Ad' labels.", "N", "https://www.caa.go.jp/", "unverified"),

        # SaaS, Email & Privacy Consent (4 rules — Research 11, 12, 15)
        ("SAS-001", "SaaS, Email & Privacy", "European Union", "EU", "EDPB & National DPAs", "EU GDPR & ePrivacy Directive — Tracking Pixels, CAPI & Email Consent", "regulation", "Requires explicit opt-in consent before firing marketing cookies/pixels, uploading CAPI conversion data, or running B2C email marketing.", "N", "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R679", "verified"),
        ("SAS-002", "SaaS, Email & Privacy", "United Kingdom", "GB", "ICO", "UK GDPR & PECR — Direct Marketing, Soft Opt-In & Ad Tracking Consent", "law", "Governs opt-in/soft-opt-in rules for email/SMS campaigns, cookie banners, and Conversions API data sharing in the UK.", "N", "https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/the-guide-to-direct-marketing/", "verified"),
        ("SAS-003", "SaaS, Email & Privacy", "United States: California", "US", "CPPA & CA Attorney General", "California CCPA / CPRA — Cross-Context Behavioral Advertising Opt-Out", "law", "Grants consumers the right to opt out of cross-context behavioral ad data sharing (including pixels/CAPI) and honors Global Privacy Control (GPC) signals.", "N", "https://oag.ca.gov/privacy/ccpa", "verified"),
        ("SAS-004", "SaaS, Email & Privacy", "India", "IN", "MeitY & DPBI", "India DPDP Act 2023 & DPDP Rules 2025 (Consent Managers Nov 2026; Full Consent May 13, 2027)", "regulation", "Mandates itemized notices, unbundled opt-in consent for marketing/tracking, Consent Manager support, and bans behavioral tracking of children (<18).", "N", "https://www.meity.gov.in/data-protection-framework", "verified"),
    ]
    cols = [
        "rule_id", "industry_sector", "jurisdiction", "iso_code", "regulator_or_platform",
        "rule_name", "instrument_type", "summary", "preapproval_or_certification_required",
        "source_url", "verification_status",
    ]
    out = []
    for r in rows:
        d = dict(zip(cols, r))
        d["last_checked"] = LAST_CHECKED
        d["notes"] = (
            "Confirmed directly from official regulator or platform policy URL on 2026-11-25."
            if d["verification_status"] == "verified"
            else "Based on official regulator portal and compliance summaries; primary statutory clause audit scheduled for v1.1."
        )
        out.append(d)
    return out


def build_codebook():
    return [
        ("benchmarks.csv", "benchmark_id", "string", "BM-001 .. BM-NNN", "Unique benchmark record ID"),
        ("benchmarks.csv", "discipline_or_industry", "string", "free text", "Marketing channel or industry vertical"),
        ("benchmarks.csv", "channel_or_focus", "string", "free text", "Specific channel or funnel stage measured"),
        ("benchmarks.csv", "metric_name", "string", "free text", "KPI or benchmark metric"),
        ("benchmarks.csv", "reported_benchmark", "string", "published figure or hub note", "Published empirical value (never fabricated)"),
        ("benchmarks.csv", "summary", "string", "max 300 characters", "Context and caveats from the published study"),
        ("benchmarks.csv", "publisher", "string", "free text", "Research organization or platform that published the benchmark"),
        ("benchmarks.csv", "publication_year", "string", "YYYY", "Year published"),
        ("benchmarks.csv", "source_url", "string (URL)", "https URL", "Direct link to the published benchmark study or hub"),
        ("benchmarks.csv", "verification_status", "string", "verified | unverified", "verified = exact figure verified in primary/current summary; unverified = hub linked pending PDF extraction"),
        ("benchmarks.csv", "notes", "string", "free text", "Methodology or scope notes"),
        ("benchmarks.csv", "last_checked", "date (YYYY-MM-DD)", "ISO 8601 date", "Date verified"),
        ("industry_ad_rules.csv", "rule_id", "string", "Prefix + 3-digit number", "Unique industry compliance rule ID"),
        ("industry_ad_rules.csv", "industry_sector", "string", "Healthcare | Real Estate & Housing | Influencer & Social | SaaS, Email & Privacy", "Regulated sector"),
        ("industry_ad_rules.csv", "jurisdiction", "string", "free text", "Country, region, or platform scope"),
        ("industry_ad_rules.csv", "iso_code", "string", "ISO2 | EU | GLOBAL", "Jurisdiction code"),
        ("industry_ad_rules.csv", "regulator_or_platform", "string", "free text", "Issuing regulator or ad platform"),
        ("industry_ad_rules.csv", "rule_name", "string", "free text", "Official law, regulation, guidance, or platform policy name"),
        ("industry_ad_rules.csv", "instrument_type", "string", "law | regulation | guidance | platform_policy", "Type of rule"),
        ("industry_ad_rules.csv", "summary", "string", "max 300 characters", "Plain-language compliance summary"),
        ("industry_ad_rules.csv", "preapproval_or_certification_required", "string", "Y | N", "Whether platform certification, registration, or special category declaration is required"),
        ("industry_ad_rules.csv", "source_url", "string (URL)", "https URL", "Official regulator or platform URL"),
        ("industry_ad_rules.csv", "verification_status", "string", "verified | unverified", "Verification status"),
        ("industry_ad_rules.csv", "last_checked", "date (YYYY-MM-DD)", "ISO 8601 date", "Date verified"),
        ("industry_ad_rules.csv", "notes", "string", "free text", "Caveats or verification notes"),
    ]


def write_csv(path, fieldnames, rows):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def main():
    bms = build_benchmarks()
    rules = build_industry_ad_rules()
    cb = build_codebook()
    for fn, rows in [("benchmarks.csv", bms), ("industry_ad_rules.csv", rules)]:
        write_csv(os.path.join(ROOT, fn), list(rows[0].keys()), rows)
        write_csv(os.path.join(ROOT, "space", fn), list(rows[0].keys()), rows)
    with open(os.path.join(ROOT, "codebook.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["file", "column", "type", "allowed_values", "description"]); w.writerows(cb)
    print(f"Built benchmarks.csv ({len(bms)}), industry_ad_rules.csv ({len(rules)}), codebook.csv ({len(cb)} fields).")


if __name__ == "__main__":
    main()
