
from flask import Flask, render_template_string
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
import io
import base64

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "Dataset" / "marketing_campaign_dataset.csv"


def chart_to_base64(fig):
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", bbox_inches="tight")
    buffer.seek(0)
    result = base64.b64encode(buffer.getvalue()).decode("utf-8")
    plt.close(fig)
    return result


@app.route("/")
def dashboard():
    data = pd.read_csv(DATA_PATH)
    data.columns = data.columns.str.strip().str.replace(" ", "_")

    # Identify campaign columns
    channel_col = "Campaign_Channel"
    revenue_col = "Revenue"
    spend_col = "Ad_Spend"
    conversion_col = "Conversions"

    required = [channel_col, revenue_col, spend_col, conversion_col]
    missing = [c for c in required if c not in data.columns]

    if missing:
        return f"Missing columns: {missing}. Available: {data.columns.tolist()}"

    for col in [revenue_col, spend_col, conversion_col]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    summary = data.groupby(channel_col)[
        [revenue_col, spend_col, conversion_col]
    ].sum().reset_index()

    summary["ROI"] = (
        (summary[revenue_col] - summary[spend_col])
        / summary[spend_col].replace(0, float("nan"))
    ) * 100

    fig, ax = plt.subplots()
    ax.bar(summary[channel_col], summary[revenue_col])
    ax.set_title("Revenue by Channel")
    ax.set_ylabel("Revenue")
    revenue_chart = chart_to_base64(fig)

    fig, ax = plt.subplots()
    ax.bar(summary[channel_col], summary[spend_col])
    ax.set_title("Advertising Spend by Channel")
    ax.set_ylabel("Ad Spend")
    spend_chart = chart_to_base64(fig)

    fig, ax = plt.subplots()
    ax.bar(summary[channel_col], summary["ROI"])
    ax.set_title("ROI by Channel")
    ax.set_ylabel("ROI (%)")
    roi_chart = chart_to_base64(fig)

    fig, ax = plt.subplots()
    ax.bar(summary[channel_col], summary[conversion_col])
    ax.set_title("Conversions by Channel")
    ax.set_ylabel("Conversions")
    conversion_chart = chart_to_base64(fig)

    total_revenue = summary[revenue_col].sum()
    total_spend = summary[spend_col].sum()
    total_conversions = summary[conversion_col].sum()

    return render_template_string("""
    <html>
    <head>
        <title>Marketing Campaign Dashboard</title>
        <style>
            body {font-family: Arial; background:#f4f6f9; margin:30px;}
            h1 {text-align:center; color:#202b45;}
            .cards {display:flex; gap:20px; margin:25px 0;}
            .card {background:white; padding:25px; flex:1;
                   border-radius:12px; text-align:center;}
            .charts {display:grid; grid-template-columns:1fr 1fr; gap:20px;}
            .chart {background:white; padding:15px; border-radius:12px;}
            img {width:100%;}
        </style>
    </head>
    <body>
        <h1>📊 Marketing Campaign Analysis Dashboard</h1>

        <div class="cards">
            <div class="card">
                <h3>Total Revenue</h3>
                <h2>₹{{ revenue }}</h2>
            </div>
            <div class="card">
                <h3>Total Ad Spend</h3>
                <h2>₹{{ spend }}</h2>
            </div>
            <div class="card">
                <h3>Total Conversions</h3>
                <h2>{{ conversions }}</h2>
            </div>
        </div>

        <div class="charts">
            <div class="chart"><img src="data:image/png;base64,{{ revenue_chart }}"></div>
            <div class="chart"><img src="data:image/png;base64,{{ spend_chart }}"></div>
            <div class="chart"><img src="data:image/png;base64,{{ roi_chart }}"></div>
            <div class="chart"><img src="data:image/png;base64,{{ conversion_chart }}"></div>
        </div>
    </body>
    </html>
    """, revenue=f"{total_revenue:,.0f}",
         spend=f"{total_spend:,.0f}",
         conversions=f"{total_conversions:,.0f}",
         revenue_chart=revenue_chart,
         spend_chart=spend_chart,
         roi_chart=roi_chart,
         conversion_chart=conversion_chart)


if __name__ == "__main__":
    app.run(debug=True)
