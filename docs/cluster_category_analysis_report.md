# Day 15: Retail Cluster Category Analysis

## 1. Objective

Analyse the category composition of each DBSCAN retail cluster to understand the types of retail businesses present in different geographic groups.

## 2. Dataset Overview

- Total retail locations: 62
- Locations assigned to clusters: 58
- Noise locations: 4
- Number of actual clusters: 5

## 3. Dominant Category by Cluster

| Cluster | Locations | Dominant Category | Dominant Count |
|---|---:|---|---:|
| 0 | 37 | fashion_and_apparel_store | 15 |
| 1 | 3 | shopping | 2 |
| 2 | 3 | restaurant | 2 |
| 3 | 11 | restaurant | 5 |
| 4 | 4 | auto_dealer | 2 |

## 4. Category Distribution

The detailed category counts and percentages are available in `outputs/cluster_category_summary.csv`.

## 5. Key Findings

- Cluster 0 contains 15 locations in its most common category: **fashion_and_apparel_store**.
- Cluster 1 contains 2 locations in its most common category: **shopping**.
- Cluster 2 contains 2 locations in its most common category: **restaurant**.
- Cluster 3 contains 5 locations in its most common category: **restaurant**.
- Cluster 4 contains 2 locations in its most common category: **auto_dealer**.
- 4 locations were classified as DBSCAN noise and were excluded from the cluster category comparison.

## 6. Output Files

- `outputs/cluster_category_summary.csv`
- `outputs/cluster_category_chart.png`
- `docs/cluster_category_analysis_report.md`

## 7. Limitations

This analysis uses mapped retail locations and their existing rule-based categories. It describes category composition within geographic clusters; it does not measure sales, customer footfall, revenue, or actual customer movement.
