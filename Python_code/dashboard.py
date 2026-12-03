
import pandas as pd
import matplotlib.pyplot as plt
import os

# Locate project folder
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load dataset
file_path = os.path.join(
    project_folder,
    "Dataset",
    "marketing_campaign_dataset.csv"
)

data = pd.read_csv(file_path)

# Calculate campaign performance
campaign = data.groupby("Campaign_Channel").agg({
    "Ad_Spend": "sum",
    "Impressions": "sum",
    "Clicks": "sum",
    "Conversions": "sum",
    "Revenue": "sum"
})

campaign["CTR"] = campaign["Clicks"] / campaign["Impressions"] * 100
campaign["Conversion_Rate"] = campaign["Conversions"] / campaign["Clicks"] * 100
campaign["CPA"] = campaign["Ad_Spend"] / campaign["Conversions"]
campaign["ROI"] = (
    (campaign["Revenue"] - campaign["Ad_Spend"])
    / campaign["Ad_Spend"]
) * 100

# Calculate overall performance
total_revenue = data["Revenue"].sum()
total_ad_spend = data["Ad_Spend"].sum()
total_conversions = data["Conversions"].sum()

overall_roi = (
    (total_revenue - total_ad_spend) / total_ad_spend
) * 100
# Display dashboard summary
print("\n========== MARKETING DASHBOARD ==========")
print("\n========== KEY PERFORMANCE INDICATORS ==========")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Total Ad Spend: ₹{total_ad_spend:,.2f}")
print(f"Total Conversions: {total_conversions}")
print(f"Overall ROI: {overall_roi:.2f}%")
print("\nTotal Revenue:", data["Revenue"].sum())
print("Total Ad Spend:", data["Ad_Spend"].sum())
print("Total Conversions:", data["Conversions"].sum())

print("\nCampaign Performance:")
print(campaign.round(2))

print("\nBest ROI Channel:", campaign["ROI"].idxmax())
print("Highest Revenue Channel:", campaign["Revenue"].idxmax())

# Create dashboard chart
fig, axes = plt.subplots(
    2, 2,
    figsize=(14, 10),
    gridspec_kw={"hspace": 0.65, "wspace": 0.35}
)

fig.patch.set_facecolor("#f4f6f9")

for ax in axes.flat:
    ax.set_facecolor("#ffffff")
    ax.grid(axis="y", linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)
fig.suptitle("MARKETING CAMPAIGN PERFORMANCE DASHBOARD", fontsize=16, fontweight="bold")
campaign["Revenue"].plot(
    kind="bar", ax=axes[0, 0], title="Revenue by Channel"
)
for container in axes[0, 0].containers:
    axes[0, 0].bar_label(container, fmt="₹%.0f", padding=3)
axes[0, 0].set_ylabel("Revenue (₹)")

campaign["Ad_Spend"].plot(
    kind="bar", ax=axes[0, 1], title="Ad Spend by Channel"
)
for container in axes[0, 1].containers:
    axes[0, 1].bar_label(container, fmt="₹%.0f", padding=3)
axes[0, 1].set_ylabel("Ad Spend (₹)")
campaign["ROI"].plot(
    kind="bar", ax=axes[1, 0], title="ROI by Channel"
)
axes[1, 0].set_ylabel("ROI (%)")
for container in axes[1, 0].containers:
    axes[1, 0].bar_label(container, fmt="%.2f%%", padding=3)
campaign["Conversions"].plot(
    kind="bar", ax=axes[1, 1], title="Conversions by Channel"
)
axes[1, 1].set_ylabel("Number of Conversions")
for container in axes[1, 1].containers:
    axes[1, 1].bar_label(container, fmt="%.0f", padding=3)
plt.tight_layout(rect=[0, 0, 1, 0.95])

# Save dashboard
graphs_folder = os.path.join(project_folder, "graphs")
os.makedirs(graphs_folder, exist_ok=True)

plt.savefig(os.path.join(graphs_folder, "Campaign_Dashboard.png"))

plt.show()

print("\nDashboard created successfully!")
