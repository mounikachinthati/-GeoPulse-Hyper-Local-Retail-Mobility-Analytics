# Day 16: Retail Cluster Geographic Comparison

## 1. Objective
Compare the geographic spread, centre coordinates and location counts of DBSCAN retail clusters in Guntur.

## 2. Dataset Overview
- Total mapped retail locations: 62
- Locations assigned to clusters: 58
- Noise locations: 4
- Number of clusters: 5

## 3. Geographic Comparison
| Cluster | Locations | Centre Latitude | Centre Longitude | Average Centre Distance (m) | Maximum Pairwise Distance (m) |
|---:|---:|---:|---:|---:|---:|
| 0 | 37 | 16.291673 | 80.447739 | 201.58 | 595.32 |
| 1 | 3 | 16.290999 | 80.459423 | 25.22 | 58.48 |
| 2 | 3 | 16.290814 | 80.452730 | 45.50 | 118.11 |
| 3 | 11 | 16.292690 | 80.452492 | 71.68 | 249.66 |
| 4 | 4 | 16.289433 | 80.460148 | 40.24 | 107.37 |

## 4. Key Findings
- Cluster 0 has the most locations (37).
- Cluster 0 has the largest maximum pairwise geographic distance (595.32 metres).
- Cluster centre coordinates are calculated using the arithmetic mean of the latitude and longitude values.

## 5. Output Files
- `outputs/cluster_geographic_comparison.csv`
- `outputs/cluster_geographic_comparison.png`
- `docs/cluster_geographic_comparison_report.md`

## 6. Limitations
The comparison uses mapped point coordinates. Geographic spread does not measure sales, customer movement, footfall or business performance. The arithmetic mean is used as a simple cluster centre, and coordinate quality may affect distance estimates.