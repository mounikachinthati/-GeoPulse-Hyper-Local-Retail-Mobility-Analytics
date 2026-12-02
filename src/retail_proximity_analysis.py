
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "processed" / "guntur_retail_locations.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
REPORT_DIR = BASE_DIR / "docs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Configuration
EARTH_RADIUS_M = 6_371_000
PROXIMITY_THRESHOLD_M = 100

# Load and validate data
df = pd.read_csv(CSV_FILE)

required_columns = [
    "place_name", "latitude", "longitude", "is_retail"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

df = df.dropna(
    subset=["place_name", "latitude", "longitude"]
).copy()

retail_df = df[
    df["is_retail"].astype(str).str.lower().isin(
        ["true", "1", "yes"]
    )
].reset_index(drop=True)

if len(retail_df) < 2:
    raise ValueError("At least two retail locations are required.")

# Calculate pairwise Haversine distances
lat = np.radians(retail_df["latitude"].to_numpy())
lon = np.radians(retail_df["longitude"].to_numpy())

lat1 = lat[:, np.newaxis]
lat2 = lat[np.newaxis, :]
lon1 = lon[:, np.newaxis]
lon2 = lon[np.newaxis, :]

dlat = lat2 - lat1
dlon = lon2 - lon1

a = (
    np.sin(dlat / 2) ** 2
    + np.cos(lat1) * np.cos(lat2)
    * np.sin(dlon / 2) ** 2
)

a = np.clip(a, 0, 1)

distance_matrix = (
    2 * EARTH_RADIUS_M * np.arcsin(np.sqrt(a))
)

# Exclude each location from its own nearest-neighbor search
np.fill_diagonal(distance_matrix, np.inf)

nearest_indices = np.argmin(distance_matrix, axis=1)
nearest_distances = distance_matrix[
    np.arange(len(retail_df)), nearest_indices
]

# Nearest-neighbor results
nearest_df = pd.DataFrame({
    "place_name": retail_df["place_name"],
    "latitude": retail_df["latitude"],
    "longitude": retail_df["longitude"],
    "nearest_retail_location": retail_df.loc[
        nearest_indices, "place_name"
    ].to_numpy(),
    "nearest_latitude": retail_df.loc[
        nearest_indices, "latitude"
    ].to_numpy(),
    "nearest_longitude": retail_df.loc[
        nearest_indices, "longitude"
    ].to_numpy(),
    "nearest_distance_m": np.round(nearest_distances, 2)
})

nearest_df = nearest_df.sort_values(
    "nearest_distance_m"
).reset_index(drop=True)

# Identify unique retail pairs within 100 meters
pair_i, pair_j = np.where(
    np.triu(
        distance_matrix <= PROXIMITY_THRESHOLD_M,
        k=1
    )
)

pairs_df = pd.DataFrame({
    "location_1": retail_df.iloc[pair_i]["place_name"].to_numpy(),
    "location_2": retail_df.iloc[pair_j]["place_name"].to_numpy(),
    "distance_m": np.round(
        distance_matrix[pair_i, pair_j], 2
    )
})

pairs_df = pairs_df.sort_values(
    "distance_m"
).reset_index(drop=True)

# Summary statistics
total_retail = len(retail_df)
average_distance = float(np.mean(nearest_distances))
median_distance = float(np.median(nearest_distances))
minimum_distance = float(np.min(nearest_distances))
maximum_distance = float(np.max(nearest_distances))

within_50m = int((nearest_distances <= 50).sum())
within_100m = int((nearest_distances <= 100).sum())

# Save CSV outputs
nearest_file = OUTPUT_DIR / "retail_nearest_neighbors.csv"
pairs_file = OUTPUT_DIR / "retail_pairs_within_100m.csv"

nearest_df.to_csv(nearest_file, index=False)
pairs_df.to_csv(pairs_file, index=False)

# Create proximity visualization
plt.figure(figsize=(11, 8))

scatter = plt.scatter(
    retail_df["longitude"],
    retail_df["latitude"],
    c=nearest_distances,
    cmap="viridis",
    s=65,
    edgecolors="black",
    alpha=0.85
)

# Draw lines between retail pairs within 100 meters
for i, j in zip(pair_i, pair_j):
    plt.plot(
        [
            retail_df.iloc[i]["longitude"],
            retail_df.iloc[j]["longitude"]
        ],
        [
            retail_df.iloc[i]["latitude"],
            retail_df.iloc[j]["latitude"]
        ],
        color="gray",
        alpha=0.35,
        linewidth=0.8
    )

plt.colorbar(
    scatter,
    label="Nearest retail location distance (meters)"
)

plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("GeoPulse - Retail Proximity Analysis in Guntur")
plt.grid(alpha=0.3)
plt.tight_layout()

chart_file = OUTPUT_DIR / "retail_proximity_map.png"
plt.savefig(chart_file, dpi=300)
plt.close()

# Generate report
report = f"""# GeoPulse - Retail Proximity Analysis

## 1. Objective
Analyze the geographic proximity of retail locations in Guntur
and identify nearby retail businesses.

## 2. Dataset Summary
- Total retail locations analyzed: {total_retail}
- Distance method: Haversine formula
- Earth radius used: {EARTH_RADIUS_M:,} meters
- Nearby pair threshold: {PROXIMITY_THRESHOLD_M} meters

## 3. Nearest Neighbor Statistics
- Minimum nearest-neighbor distance: {minimum_distance:.2f} m
- Average nearest-neighbor distance: {average_distance:.2f} m
- Median nearest-neighbor distance: {median_distance:.2f} m
- Maximum nearest-neighbor distance: {maximum_distance:.2f} m

## 4. Proximity Summary
- Locations with nearest neighbor within 50 m: {within_50m}
- Locations with nearest neighbor within 100 m: {within_100m}
- Unique retail pairs within 100 m: {len(pairs_df)}

## 5. Closest Retail Locations

{nearest_df.head(10)[
    ["place_name", "nearest_retail_location", "nearest_distance_m"]
].to_string(index=False)}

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
"""

report_file = REPORT_DIR / "retail_proximity_analysis_report.md"
report_file.write_text(report, encoding="utf-8")

# Display results
print("GEOPULSE - RETAIL PROXIMITY ANALYSIS")
print("=" * 45)
print("Total retail locations:", total_retail)
print("Average nearest distance:", round(average_distance, 2), "m")
print("Median nearest distance:", round(median_distance, 2), "m")
print("Locations within 50 m:", within_50m)
print("Locations within 100 m:", within_100m)
print("Unique pairs within 100 m:", len(pairs_df))

print("\nTop 10 nearest-neighbor results:")
print(
    nearest_df[
        ["place_name", "nearest_retail_location", "nearest_distance_m"]
    ].head(10).to_string(index=False)
)

print("\nOutput files:")
print("Nearest neighbors:", nearest_file)
print("Nearby pairs:", pairs_file)
print("Proximity map:", chart_file)
print("Analysis report:", report_file)
