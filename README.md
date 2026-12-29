# Marketing Campaign Analysis

A Python-based project for analyzing marketing campaign data and comparing the performance of different advertising channels.

The project uses Pandas for data processing, Matplotlib for visualization, and Streamlit to display the analysis through an interactive dashboard.

## About the Project

The main purpose of this project is to understand how different marketing channels perform based on advertising expenditure, revenue, impressions, clicks, and conversions.

The dashboard allows users to select campaign channels and view the corresponding performance metrics.

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- Streamlit
- NumPy
- Visual Studio Code

## Analysis Performed

- Loaded and explored the marketing campaign dataset.
- Checked dataset information and missing values.
- Compared advertising expenditure across campaign channels.
- Analyzed revenue and conversions.
- Calculated Return on Investment (ROI).
- Created graphs to compare campaign performance.
- Built an interactive dashboard using Streamlit.

## Project Structure

```text
Marketing-campaign-analysis/
│
├── Dataset/
│   └── marketing_campaign_dataset.csv
│
├── graphs/
│   ├── Campaign_Dashboard.png
│   ├── Revenue_vs_AdSpend.png
│   └── ROI_Analysis.png
│
├── Python_code/
│   ├── main.py
│   └── dashboard.py
│
├── app.py
├── requirements.txt
└── README.md
```

## Running the Project

**1. Install the required libraries**

```bash
python -m pip install -r requirements.txt
```

**2. Start the Streamlit application**

```bash
python -m streamlit run app.py
```

**3. Open the dashboard**

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Results

Based on the current dataset:

- Email has the highest ROI among the three campaign channels.
- Social Media also shows good returns.
- Google Ads has a comparatively lower ROI.

These results are based on the dataset used in this project.

## Author

**Harshitha S**

Interested in Python, data analytics, and building practical applications.