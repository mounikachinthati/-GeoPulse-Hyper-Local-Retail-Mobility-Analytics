&#x20;GeoPulse – Retail Cluster Analysis Report



\*\*Day:\*\* 14  

\*\*Project:\*\* GeoPulse – Hyper-Local Retail Mobility Analytics  

\*\*Study Area:\*\* Guntur, Andhra Pradesh



1\. Objective

To identify geographical clusters of retail businesses using their latitude and longitude coordinates and understand the spatial concentration of retail locations.



&#x20;2. Methodology

\- Loaded the processed Guntur retail locations dataset.

\- Selected records classified as retail businesses.

\- Removed records with missing geographical coordinates.

\- Applied DBSCAN clustering using the Haversine distance metric.

\- Set the neighbourhood distance (`eps`) to 100 metres.

\- Set the minimum number of locations (`min\_samples`) to 3.

\- Generated cluster assignments and a geographical scatter plot.



&#x20;3. Dataset Summary

\- Total mapped locations in the dataset: 200

\- Total retail locations analysed: 62

\- Geographical coordinates used: Latitude and Longitude



4\. Results



| Metric | Result |

|---|---:|

| Total retail locations | 62 |

| Clusters identified | 5 |

| Locations assigned to clusters | 58 |

| Noise locations | 4 |



&#x20;Cluster-wise Summary



| Cluster ID | Locations | Unique Categories |

|---|---:|---:|

| 0 | 37 | 11 |

| 1 | 3 | 2 |

| 2 | 3 | 2 |

| 3 | 11 | 6 |

| 4 | 4 | 3 |



&#x20;5. Key Findings

\- Five geographical retail clusters were identified.

\- Cluster 0 was the largest, containing 37 retail locations.

\- Cluster 3 contained 11 retail locations.

\- The remaining three clusters contained 3, 3 and 4 locations respectively.

\- Four retail locations were classified as noise because they did not satisfy the selected clustering requirements.



&#x20;6. Output Files

\- `outputs/retail\_clusters.csv`

\- `outputs/retail\_cluster\_summary.csv`

\- `outputs/retail\_cluster\_map.png`



7\. Tools and Technologies

Python, Pandas, NumPy, Matplotlib, Scikit-learn and DBSCAN.



&#x20;8. Conclusion

The analysis identified five retail clusters in the selected Guntur study area. The results demonstrate how density-based clustering can help identify geographical concentrations of retail businesses. These findings can support further location-based retail analysis.



\*\*Limitation:\*\* The analysis uses mapped business locations and does not contain customer movement, sales or footfall data. Cluster results depend on the selected distance and minimum-sample parameters.

