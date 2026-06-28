# sustainable-fashion-transparency
# Sustainable Fashion Transparency Analysis
**Tools:** Python | SQL | Power BI | Looker Studio | Claude.ai | ChatGPT Advanced Data Analysis  
**Data Source:** Fashion Revolution Transparency Index 2024 | Wikirate (CC BY 4.0) 

---

## Project Overview

This project was built to answer a globally relevant question: **Are major fashion brands actually transparent about their sustainability practices or are they hiding what matters most?**

Using Fashion Revolution's 2024 Transparency Index (real disclosed data on 7 of the world's largest fashion brands across 79 sustainability metrics) this analysis identifies where the industry is failing and produces actionable recommendations for a hypothetical global sustainability policy advocate.

---

## Key Findings

**Finding 1: Climate commitments exist but evidence suggests otherwise.**  
Zero out of 7 brands disclose a full Scope 3 supply chain emissions breakdown, which is the metric that represents 80-90% of fashion's actual carbon footprint. Brands publicly commit to decarbonisation while withholding the data that would verify those commitments.

**Finding 2: Worker welfare claims cannot be confirmed.**  
Only 1 out of 7 brands publishes verifiable data on the percentage of supply chain workers earning a living wage. The remaining 6 brands make statements about worker conditions that cannot be independently confirmed.

**Finding 3: Transparency performance varies significantly across brands.**  
The average transparency score across all 7 brands is 39.7%. Puma (67.1%) and H&M (65.8%) lead the industry, scoring nearly 3x higher than Adidas and Marks & Spencer (both 21.5%). Adidas left 53 out of 79 sustainability questions completely unanswered, which is a pattern of deliberate avoidance rather than simple non-compliance.

---

## Recommendations

1. **Require a Scope 3 emissions disclosure** — voluntary commitments are not producing verifiable outcomes
2. **Establish a living wage verification standard** — shift accountability from stated intentions to measurable outcomes
3. **Apply targeted pressure on lowest performing brands** — Adidas and Marks & Spencer represent the greatest disclosure gaps

---

## AI Methodology

This project was built using a multi-tool AI-assisted workflow:

| Tool | Purpose |
|---|---|
| ChatGPT Advanced Data Analysis | Rapid EDA, distribution visualization, initial pattern identification |
| Claude.ai | Business hypothesis generation, analytical interpretation, recommendation framework |
| Power BI | Interactive dashboard — 3 pages, KPI cards, treemap, decomposition tree |
| Looker Studio | Cross-platform dashboard — scorecards, bar chart, dropdown filter |

All AI outputs were critically reviewed, independently validated, and rewritten where necessary. The analyst owned all final conclusions and recommendations.

---

## Project Structure
**sustainable-fashion-transparency/**  
- data/ — raw and processed CSV files  
- analysis/ — Python EDA and SQL scripts  
- dashboards/ — Power BI .pbix file  
- memo/ — Executive summary Word document  
- README.md

---

## Dashboards

**Power BI** — 3 page interactive dashboard
- Page 1: Brand Transparency Overview
- Page 2: Climate and Worker Accountability
- Page 3: Transparency Score Deep Dive

**Looker Studio** — Cross-platform dashboard with dropdown filter

---

## Data Source

Fashion Revolution. (2024). *Fashion Transparency Index 2024 — What Fuels Fashion Edition.* Published in partnership with Wikirate. Licensed under CC BY 4.0. Retrieved from wikirate.org.

---

## About

Built by Sana Shaik — Data Analyst candidate based in Dallas, TX.  
[LinkedIn](https://linkedin.com/in/sana-shaik) | [GitHub](https://github.com/Sanafshaik01)
