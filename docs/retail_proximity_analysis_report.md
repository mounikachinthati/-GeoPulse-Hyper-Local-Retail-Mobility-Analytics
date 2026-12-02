# GeoPulse - Retail Proximity Analysis

## 1. Objective
Analyze the geographic proximity of retail locations in Guntur
and identify nearby retail businesses.

## 2. Dataset Summary
- Total retail locations analyzed: 62
- Distance method: Haversine formula
- Earth radius used: 6,371,000 meters
- Nearby pair threshold: 100 meters

## 3. Nearest Neighbor Statistics
- Minimum nearest-neighbor distance: 0.05 m
- Average nearest-neighbor distance: 42.29 m
- Median nearest-neighbor distance: 33.12 m
- Maximum nearest-neighbor distance: 252.86 m

## 4. Proximity Summary
- Locations with nearest neighbor within 50 m: 43
- Locations with nearest neighbor within 100 m: 58
- Unique retail pairs within 100 m: 135

## 5. Closest Retail Locations

                                          place_name                              nearest_retail_location  nearest_distance_m
                                            Duroflex                           Mahindra Pioneer Autoworld                0.05
                          Mahindra Pioneer Autoworld                                             Duroflex                0.05
                              Vijay Krishna Graphics            Venkateshwara and Company Offset Printers                0.97
           Venkateshwara and Company Offset Printers                               Vijay Krishna Graphics                0.97
                                       Durga Glasses                       New Telugunadu Family Articles                1.75
                      New Telugunadu Family Articles                                        Durga Glasses                1.75
                         Sree G V R C Medical Stores                                    Bharath Shoe Mart               11.15
                                   Bharath Shoe Mart                          Sree G V R C Medical Stores               11.15
Chandanaz - The Authentic Jeweller - Gold and Silver                                    Chandana Brothers               11.80
                                   Chandana Brothers Chandanaz - The Authentic Jeweller - Gold and Silver               11.80

## 6. Output Files
- outputs/retail_nearest_neighbors.csv
- outputs/retail_pairs_within_100m.csv
- outputs/retail_proximity_map.png

## 7. Methodology
The Haversine formula was used to estimate distances between
latitude and longitude coordinates on Earth's surface.

For every retail location, the closest other retail location
was identified. Unique location pairs within 100 meters were
also extracted.

## 8. Limitations
- Distances are straight-line geographic estimates, not road distances.
- The analysis does not measure actual customer movement or footfall.
- Results depend on the completeness and accuracy of mapped locations.
- Nearby businesses are not necessarily competitors.

## 9. Conclusion
The analysis measures the geographic proximity of retail
locations and identifies nearby business pairs. These results
can support further retail cluster and location-based analysis.
