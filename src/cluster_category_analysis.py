
import os
import pandas as pd
import matplotlib.pyplot as plt

# Project paths
INPUT_FILE = "outputs/retail_clusters.csv"
OUTPUT_DIR = "outputs"
REPORT_DIR = "docs"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

# Load clustered retail data
df = pd.read_csv(INPUT_FILE)

required_columns = ["place_name", "category", "cluster_id"]
for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")

df["category"] = df["category"].fillna("Unknown")
df["cluster_id"] = df["cluster_id"].astype(int)

# Separate noise points from actual clusters
clustered_df = df[df["cluster_id"] != -1].copy()
noise_df = df[df["cluster_id"] == -1].copy()

# Category counts and percentages per cluster
summary = (
    clustered_df.groupby(["cluster_id", "category"])
    .size()
    .reset_index(name="location_count")
)

cluster_sizes = clustered_df.groupby("cluster_id").size()

summary["cluster_size"] = summary["cluster_id"].map(cluster_sizes)
summary["percentage_of_cluster"] = (
    summary["location_count"] / summary["cluster_size"] * 100
).round(2)

summary = summary.sort_values(
    ["cluster_id", "location_count"],
    ascending=[True, False]
)

summary.to_csv(
    os.path.join(OUTPUT_DIR, "cluster_category_summary.csv"),
    index=False
)

# Identify the dominant category in each cluster
dominant = (
    summary.sort_values(
        ["cluster_id", "location_count", "category"],
        ascending=[True, False, True]
    )
    .drop_duplicates("cluster_id")
)

# Category distribution chart: top 8 categories overall
category_totals = clustered_df["category"].value_counts()
top_categories = category_totals.head(8).index

chart_df = clustered_df.copy()
chart_df["chart_category"] = chart_df["category"].where(
    chart_df["category"].isin(top_categories),
    "Other categories"
)

chart_data = pd.crosstab(
    chart_df["cluster_id"],
    chart_df["chart_category"]
)

chart_data.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 7)
)

plt.title("Retail Category Distribution Across DBSCAN Clusters")
plt.xlabel("Cluster ID")
plt.ylabel("Number of Retail Locations")
plt.xticks(rotation=0)
plt.legend(title="Retail Category", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "cluster_category_chart.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# Generate analysis report
report = []

report.append("# Day 15: Retail Cluster Category Analysis\n")
report.append("## 1. Objective\n")
report.append(
    "Analyse the category composition of each DBSCAN retail cluster "
    "to understand the types of retail businesses present in different "
    "geographic groups.\n"
)

report.append("## 2. Dataset Overview\n")
report.append(f"- Total retail locations: {len(df)}")
report.append(f"- Locations assigned to clusters: {len(clustered_df)}")
report.append(f"- Noise locations: {len(noise_df)}")
report.append(f"- Number of actual clusters: {clustered_df['cluster_id'].nunique()}\n")

report.append("## 3. Dominant Category by Cluster\n")
report.append("| Cluster | Locations | Dominant Category | Dominant Count |")
report.append("|---|---:|---|---:|")

for _, row in dominant.iterrows():
    cluster_id = int(row["cluster_id"])
    size = int(cluster_sizes.loc[cluster_id])
    report.append(
        f"| {cluster_id} | {size} | {row['category']} | "
        f"{int(row['location_count'])} |"
    )

report.append("\n## 4. Category Distribution\n")
report.append(
    "The detailed category counts and percentages are available in "
    "`outputs/cluster_category_summary.csv`.\n"
)

report.append("## 5. Key Findings\n")
for _, row in dominant.iterrows():
    report.append(
        f"- Cluster {int(row['cluster_id'])} contains "
        f"{int(row['location_count'])} locations in its most common "
        f"category: **{row['category']}**."
    )

report.append(
    f"- {len(noise_df)} locations were classified as DBSCAN noise "
    "and were excluded from the cluster category comparison."
)

report.append("\n## 6. Output Files\n")
report.append("- `outputs/cluster_category_summary.csv`")
report.append("- `outputs/cluster_category_chart.png`")
report.append("- `docs/cluster_category_analysis_report.md`")

report.append("\n## 7. Limitations\n")
report.append(
    "This analysis uses mapped retail locations and their existing "
    "rule-based categories. It describes category composition within "
    "geographic clusters; it does not measure sales, customer footfall, "
    "revenue, or actual customer movement.\n"
)

report_path = os.path.join(
    REPORT_DIR, "cluster_category_analysis_report.md"
)

with open(report_path, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# Display results
print("\n========== DAY 15 RESULTS ==========")
print(f"Total retail locations: {len(df)}")
print(f"Clustered locations: {len(clustered_df)}")
print(f"Noise locations: {len(noise_df)}")
print(f"Number of clusters: {clustered_df['cluster_id'].nunique()}")

print("\n--- Category Summary ---")
print(summary.to_string(index=False))

print("\n--- Dominant Category per Cluster ---")
print(dominant[
    ["cluster_id", "category", "location_count"]
].to_string(index=False))

print("\nFiles generated successfully:")
print("1. outputs/cluster_category_summary.csv")
print("2. outputs/cluster_category_chart.png")
print("3. docs/cluster_category_analysis_report.md")
