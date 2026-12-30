
import streamlit as st
import pandas as pd
from pathlib import Path

# Page settings
st.set_page_config(
    page_title="Marketing Campaign Analysis",
    page_icon="📊",
    layout="wide"
)

# Project folders
BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "Dataset" / "marketing_campaign_dataset.csv"
GRAPH_DIR = BASE_DIR / "graphs"

# Dashboard heading
st.title("📊 Marketing Campaign Analysis Dashboard")
st.write("Analyze marketing performance across different campaign channels.")

try:
    # Load dataset
    data = pd.read_csv(DATA_PATH)

    # Convert dataset columns into numeric values
    numeric_columns = [
    "Age",
    "Income",
    "Ad_Spend",
    "Impressions",
    "Clicks",
    "Conversions",
    "Revenue"
]        

    for col in numeric_columns:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    data = data.fillna(0)

    data.columns = data.columns.str.strip()
    data.columns = data.columns.str.replace(" ", "_")

    st.write("Dataset Columns:", data.columns.tolist())

    # Sidebar filter
    st.sidebar.header("Dashboard Filters")


    if "Campaign_Channel" in data.columns:
        channels = sorted(
    data["Campaign_Channel"]
    .dropna()
    .astype(str)
    .str.strip()
    .loc[lambda x: ~x.isin(["0", "Campaign_Channel", ""])]
    .unique()
)

        selected_channels = st.sidebar.multiselect(
            "Select Campaign Channel",
            channels,
            default=channels
        )

        data = data[data["Campaign_Channel"].isin(selected_channels)]

    # KPI section
    st.header("Campaign Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Ad Spend", f"{data['Ad_Spend'].sum():,.0f}")
    col2.metric("Total Impressions", f"{data['Impressions'].sum():,.0f}")
    col3.metric("Total Clicks", f"{data['Clicks'].sum():,.0f}")
    col4.metric("Total Conversions", f"{data['Conversions'].sum():,.0f}")

    st.divider()

    # Display saved graphs
    st.header("Marketing Campaign Analysis")

    graph_files = [
        ("Campaign Dashboard", "Campaign_Dashboard.png"),
        ("Revenue vs Ad Spend", "Revenue_vs_AdSpend.png"),
        ("ROI Analysis", "ROI_Analysis.png")
    ]

    for title, filename in graph_files:
        graph_path = GRAPH_DIR / filename

        if graph_path.exists():
            st.subheader(title)
            st.image(str(graph_path), use_container_width=True)
        else:
            st.warning(f"Missing graph: {filename}")

    st.success("Marketing Campaign Analysis loaded successfully!")

except FileNotFoundError:
  st.error("Dataset or graph file not found. Check your project folders.")

except Exception as e:
    st.error(f"Error: {e}")
