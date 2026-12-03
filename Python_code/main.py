
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. Find and load the dataset
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

file_path = os.path.join(
    project_folder,
    "Dataset",
    "marketing_campaign_dataset.csv"
)

data = pd.read_csv(file_path)

print("\n===== MARKETING CAMPAIGN ANALYSIS =====")

# 2. Explore the dataset
print("\nFirst 5 Records:")
print(data.head())

print("\nDataset Information:")
data.info()

print("\nStatistical Summary:")
print(data.describe())

print("\nMissing Values:")
print(data.isnull().sum())

# 3. Group campaign results by channel
campaign = data.groupby("Campaign_Channel").agg({
    "Ad_Spend": "sum",
    "Impressions": "sum",
    "Clicks": "sum",
    "Conversions": "sum",
    "Revenue": "sum"
})

# 4. Calculate marketing KPIs
campaign["CTR"] = (
    campaign["Clicks"] / campaign["Impressions"]
) * 100

campaign["Conversion_Rate"] = (
    campaign["Conversions"] / campaign["Clicks"]
) * 100

campaign["CPA"] = (
    campaign["Ad_Spend"] / campaign["Conversions"]
)

campaign["ROI"] = (
    (campaign["Revenue"] - campaign["Ad_Spend"])
    / campaign["Ad_Spend"]
) * 100

print("\n===== CAMPAIGN PERFORMANCE =====")
print(campaign.round(2))

# 5. Save graphs in the graphs folder
graphs_folder = os.path.join(project_folder, "graphs")
os.makedirs(graphs_folder, exist_ok=True)

# 6. ROI graph
plt.figure(figsize=(8, 5))
campaign["ROI"].plot(kind="bar", title="ROI by Campaign Channel")
plt.xlabel("Campaign Channel")
plt.ylabel("ROI (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(graphs_folder, "ROI_Analysis.png"))
plt.show()

# 7. Revenue vs Ad Spend graph
plt.figure(figsize=(8, 5))

campaign[["Ad_Spend", "Revenue"]].plot(
    kind="bar",
    figsize=(8, 5),
    title="Revenue vs Ad Spend"
)

plt.xlabel("Campaign Channel")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    os.path.join(graphs_folder, "Revenue_vs_AdSpend.png")
)

plt.close()


# 8. Identify the best-performing channels
print("\n===== KEY INSIGHTS =====")
print("Best ROI Channel:", campaign["ROI"].idxmax())
print("Lowest CPA Channel:", campaign["CPA"].idxmin())
print("Highest Revenue Channel:", campaign["Revenue"].idxmax())

print("\n===== ANALYSIS COMPLETED =====")
