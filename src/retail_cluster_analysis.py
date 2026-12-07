
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "data" / "processed" / "guntur_retail_locations.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(INPUT_FILE)

# Select retail locations with valid coordinates
retail = df[df["is_retail"] == True].copy()
retail = retail.dropna(subset=["latitude", "longitude"])

print("Total retail locations:", len(retail))

# DBSCAN clustering using Haversine distance
coordinates = np.radians(
    retail[["latitude", "longitude"]].to_numpy()
)

earth_radius = 6371000  # metres
epsilon = 100 / earth_radius

model = DBSCAN(
    eps=epsilon,
    min_samples=3,
    metric="haversine",
    algorithm="ball_tree"
)

retail["cluster_id"] = model.fit_predict(coordinates)

# Cluster summary
clustered = retail[retail["cluster_id"] != -1]
noise = retail[retail["cluster_id"] == -1]

summary = (
    clustered.groupby("cluster_id")
    .agg(
        location_count=("place_name", "count"),
        latitude=("latitude", "mean"),
        longitude=("longitude", "mean"),
        categories=("category", "nunique")
    )
    .reset_index()
)

summary.to_csv(OUTPUT_DIR / "retail_cluster_summary.csv", index=False)
retail.to_csv(OUTPUT_DIR / "retail_clusters.csv", index=False)

# Visualization
plt.figure(figsize=(10, 7))

cluster_ids = sorted(retail["cluster_id"].unique())

for cluster_id in cluster_ids:
    group = retail[retail["cluster_id"] == cluster_id]

    label = "Noise" if cluster_id == -1 else f"Cluster {cluster_id}"

    plt.scatter(
        group["longitude"],
        group["latitude"],
        s=55,
        alpha=0.8,
        label=label
    )

plt.title("GeoPulse – Retail Location Clusters in Guntur")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "retail_cluster_map.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Results
cluster_count = len(summary)
clustered_count = len(clustered)
noise_count = len(noise)

print("\nRETAIL CLUSTER ANALYSIS")
print("-----------------------")
print("Total retail locations:", len(retail))
print("Clusters identified:", cluster_count)
print("Locations in clusters:", clustered_count)
print("Noise locations:", noise_count)

print("\nCluster summary:")
print(summary.to_string(index=False))

print("\nOutput files generated successfully.")
