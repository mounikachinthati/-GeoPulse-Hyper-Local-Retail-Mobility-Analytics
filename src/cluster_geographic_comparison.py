
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = "outputs/retail_clusters.csv"
OUTPUT_DIR = "outputs"
REPORT_DIR = "docs"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

# Load data
df = pd.read_csv(INPUT_FILE)

required = ["place_name", "latitude", "longitude", "cluster_id"]
for col in required:
    if col not in df.columns:
        raise ValueError(f"Missing required column: {col}")

df = df.dropna(subset=["latitude", "longitude"]).copy()
df["cluster_id"] = df["cluster_id"].astype(int)

# Haversine distance in metres
def haversine_matrix(latitudes, longitudes):
    earth_radius = 6371000

    lat = np.radians(latitudes)
    lon = np.radians(longitudes)

    lat_diff = lat[:, None] - lat[None, :]
    lon_diff = lon[:, None] - lon[None, :]

    a = (
        np.sin(lat_diff / 2) ** 2
        + np.cos(lat[:, None])
        * np.cos(lat[None, :])
        * np.sin(lon_diff / 2) ** 2
    )

    return 2 * earth_radius * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


# Separate clusters and noise
clustered = df[df["cluster_id"] != -1].copy()
noise = df[df["cluster_id"] == -1].copy()

results = []

for cluster_id, group in clustered.groupby("cluster_id"):
    latitudes = group["latitude"].to_numpy()
    longitudes = group["longitude"].to_numpy()

    center_lat = latitudes.mean()
    center_lon = longitudes.mean()

    distances = haversine_matrix(latitudes, longitudes)

    # Distance from each point to cluster centre
    center_distances = haversine_matrix(
        latitudes,
        longitudes
    )[:, 0] if False else None

    center_lat_array = np.append(latitudes, center_lat)
    center_lon_array = np.append(longitudes, center_lon)

    center_distance_matrix = haversine_matrix(
        center_lat_array,
        center_lon_array
    )
    distances_to_center = center_distance_matrix[:-1, -1]

    upper_triangle = distances[np.triu_indices(len(group), k=1)]

    max_pair_distance = (
        float(upper_triangle.max()) if len(upper_triangle) else 0.0
    )

    results.append({
        "cluster_id": int(cluster_id),
        "location_count": len(group),
        "center_latitude": round(center_lat, 6),
        "center_longitude": round(center_lon, 6),
        "north_south_span_m": round(
            (latitudes.max() - latitudes.min()) * 111320, 2
        ),
        "east_west_span_m": round(
            (longitudes.max() - longitudes.min())
            * 111320 * np.cos(np.radians(center_lat)), 2
        ),
        "average_distance_from_center_m": round(
            distances_to_center.mean(), 2
        ),
        "maximum_distance_from_center_m": round(
            distances_to_center.max(), 2
        ),
        "maximum_pairwise_distance_m": round(
            max_pair_distance, 2
        )
    })

summary = pd.DataFrame(results).sort_values("cluster_id")

summary.to_csv(
    os.path.join(OUTPUT_DIR, "cluster_geographic_comparison.csv"),
    index=False
)

# Create geographic scatter plot
plt.figure(figsize=(11, 8))

for cluster_id, group in clustered.groupby("cluster_id"):
    plt.scatter(
        group["longitude"],
        group["latitude"],
        label=f"Cluster {cluster_id}",
        s=65,
        alpha=0.8
    )

if not noise.empty:
    plt.scatter(
        noise["longitude"],
        noise["latitude"],
        label="Noise",
        marker="x",
        s=65
    )

plt.title("Geographic Comparison of Guntur Retail Clusters")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.legend()
plt.grid(alpha=0.25)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "cluster_geographic_comparison.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# Generate report
report = [
    "# Day 16: Retail Cluster Geographic Comparison",
    "",
    "## 1. Objective",
    "Compare the geographic spread, centre coordinates and location counts "
    "of DBSCAN retail clusters in Guntur.",
    "",
    "## 2. Dataset Overview",
    f"- Total mapped retail locations: {len(df)}",
    f"- Locations assigned to clusters: {len(clustered)}",
    f"- Noise locations: {len(noise)}",
    f"- Number of clusters: {len(summary)}",
    "",
    "## 3. Geographic Comparison",
    "| Cluster | Locations | Centre Latitude | Centre Longitude | "
    "Average Centre Distance (m) | Maximum Pairwise Distance (m) |",
    "|---:|---:|---:|---:|---:|---:|"
]

for _, row in summary.iterrows():
    report.append(
        f"| {int(row['cluster_id'])} "
        f"| {int(row['location_count'])} "
        f"| {row['center_latitude']:.6f} "
        f"| {row['center_longitude']:.6f} "
        f"| {row['average_distance_from_center_m']:.2f} "
        f"| {row['maximum_pairwise_distance_m']:.2f} |"
    )

largest = summary.loc[summary["location_count"].idxmax()]
widest = summary.loc[
    summary["maximum_pairwise_distance_m"].idxmax()
]

report.extend([
    "",
    "## 4. Key Findings",
    f"- Cluster {int(largest['cluster_id'])} has the most locations "
    f"({int(largest['location_count'])}).",
    f"- Cluster {int(widest['cluster_id'])} has the largest maximum "
    f"pairwise geographic distance "
    f"({widest['maximum_pairwise_distance_m']:.2f} metres).",
    "- Cluster centre coordinates are calculated using the arithmetic "
    "mean of the latitude and longitude values.",
    "",
    "## 5. Output Files",
    "- `outputs/cluster_geographic_comparison.csv`",
    "- `outputs/cluster_geographic_comparison.png`",
    "- `docs/cluster_geographic_comparison_report.md`",
    "",
    "## 6. Limitations",
    "The comparison uses mapped point coordinates. Geographic spread does "
    "not measure sales, customer movement, footfall or business performance. "
    "The arithmetic mean is used as a simple cluster centre, and coordinate "
    "quality may affect distance estimates."
])

report_path = os.path.join(
    REPORT_DIR,
    "cluster_geographic_comparison_report.md"
)

with open(report_path, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# Display results
print("\n========== DAY 16 RESULTS ==========")
print("Total retail locations:", len(df))
print("Clustered locations:", len(clustered))
print("Noise locations:", len(noise))

print("\n--- Geographic Comparison ---")
print(summary.to_string(index=False))

print("\nGenerated files:")
print("1. outputs/cluster_geographic_comparison.csv")
print("2. outputs/cluster_geographic_comparison.png")
print("3. docs/cluster_geographic_comparison_report.md")
