import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Afficionado Coffee Roasters — Demand Forecasting",
    page_icon="☕",
    layout="wide",
)

# Resolve data directory cleanly (works locally & on Streamlit Cloud)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
if not os.path.exists(DATA_DIR):
    DATA_DIR = "data"


@st.cache_data
def load_data():
    daily_hist = pd.read_csv(
        os.path.join(DATA_DIR, "daily_store.csv"), parse_dates=["transaction_date"]
    )
    forecasts = pd.read_csv(
        os.path.join(DATA_DIR, "daily_forecasts.csv"), parse_dates=["date"]
    )
    metrics = pd.read_csv(os.path.join(DATA_DIR, "model_metrics.csv"))
    hourly_dow = pd.read_csv(os.path.join(DATA_DIR, "hourly_profile_dow.csv"))
    return daily_hist, forecasts, metrics, hourly_dow


daily_hist, forecasts, metrics, hourly_dow = load_data()

# ---------- SIDEBAR CONTROLS ----------
st.sidebar.title("☕ Dashboard Controls")
stores = sorted(daily_hist["store_location"].unique().tolist())
selected_store = st.sidebar.selectbox("Select Store Location", stores)

metric_mode = st.sidebar.radio(
    "Forecast Metric",
    ["Revenue ($)", "Quantity (Units)"],
)
is_rev = metric_mode == "Revenue ($)"

horizon = st.sidebar.slider("Forecast Horizon (Days)", min_value=1, max_value=30, value=14)
hist_window = st.sidebar.slider("Historical Lookback (Days)", min_value=14, max_value=90, value=45)

st.sidebar.markdown("---")
st.sidebar.caption("Dataset: 149,116 transactions (Jan–Jun 2025) across 3 NYC stores.")

# Filter data for selected store
hist_s = daily_hist[daily_hist["store_location"] == selected_store].sort_values("transaction_date").tail(hist_window)
fc_s = forecasts[forecasts["store_location"] == selected_store].sort_values("date").head(horizon)
met_s = metrics[metrics["store_location"] == selected_store].sort_values("Accuracy_%", ascending=False)
hr_s = hourly_dow[hourly_dow["store_location"] == selected_store].copy()

best_row = met_s.iloc[0]
hist_col = "total_revenue" if is_rev else "total_qty"
pred_col = "pred_revenue" if is_rev else "pred_qty"
low_col = "rev_lower" if is_rev else "qty_lower"
high_col = "rev_upper" if is_rev else "qty_upper"
hr_col = "avg_revenue" if is_rev else "avg_qty"
y_label = "Revenue ($)" if is_rev else "Units Sold"

# Peak hour for selected store
peak_hour_val = int(hr_s.groupby("hour")[hr_col].mean().idxmax())
peak_capture_rate = round(100 - float(best_row["Peak_Error_%"]), 2)
avg_fc = fc_s[pred_col].mean()

# ---------- HEADER & KPI CARDS ----------
st.title(f"☕ Afficionado Coffee Roasters — {selected_store}")
st.markdown(
    "Data-driven **short- & medium-term demand forecasting**, peak-hour analysis, and model benchmarking."
)

c1, c2, c3, c4 = st.columns(4)
c1.metric(
    "Best Model Accuracy",
    f"{best_row['Accuracy_%']:.2f}%",
    help=f"Top model: {best_row['model']} (MAPE: {best_row['MAPE_%']:.2f}%)",
)
c2.metric(
    f"Avg Forecast ({horizon}D)",
    f"${avg_fc:,.2f}" if is_rev else f"{avg_fc:,.1f} units",
)
c3.metric(
    "Peak Capture Rate",
    f"{peak_capture_rate:.2f}%",
    help=f"100% minus Peak Error Rate ({best_row['Peak_Error_%']:.2f}%)",
)
c4.metric(
    "Peak Rush Hour",
    f"{peak_hour_val}:00",
    help="Highest average hourly demand window",
)

st.markdown("---")

# ---------- MAIN FORECAST CHART ----------
st.subheader(f"📈 Daily {metric_mode} Forecast — Next {horizon} Days")

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        x=hist_s["transaction_date"],
        y=hist_s[hist_col],
        mode="lines+markers",
        name="Historical Actuals",
        line=dict(color="#6F4E37", width=2),
        marker=dict(size=4),
    )
)
fig.add_trace(
    go.Scatter(
        x=fc_s["date"],
        y=fc_s[high_col],
        mode="lines",
        line=dict(width=0),
        showlegend=False,
        hoverinfo="skip",
    )
)
fig.add_trace(
    go.Scatter(
        x=fc_s["date"],
        y=fc_s[low_col],
        mode="lines",
        fill="tonexty",
        fillcolor="rgba(230, 126, 34, 0.2)",
        line=dict(width=0),
        name="95% Prediction Interval",
        hoverinfo="skip",
    )
)
fig.add_trace(
    go.Scatter(
        x=fc_s["date"],
        y=fc_s[pred_col],
        mode="lines+markers",
        name="Forecast",
        line=dict(color="#E67E22", width=2.5, dash="dash"),
        marker=dict(size=5),
    )
)
fig.update_layout(
    xaxis_title="Date",
    yaxis_title=y_label,
    hovermode="x unified",
    height=420,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)
st.plotly_chart(fig, use_container_width=True)

# ---------- HOURLY HEATMAP & MODEL COMPARISON ----------
left, right = st.columns([1.2, 1])

with left:
    st.subheader("🔥 Hourly Demand Heatmap (Day × Hour)")
    day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    hr_s["day_name"] = hr_s["dayofweek"].map(dict(enumerate(day_names)))
    hm = hr_s.pivot_table(index="day_name", columns="hour", values=hr_col, aggfunc="mean").reindex(day_names)
    fig_hm = px.imshow(
        hm,
        color_continuous_scale="YlOrBr",
        labels=dict(x="Hour of Day (24h)", y="Day", color=y_label),
        aspect="auto",
    )
    fig_hm.update_layout(height=360)
    st.plotly_chart(fig_hm, use_container_width=True)

with right:
    st.subheader("🏆 Model Comparison (Accuracy %)")
    fig_mod = px.bar(
        met_s,
        x="Accuracy_%",
        y="model",
        orientation="h",
        color="Accuracy_%",
        color_continuous_scale="Brwnyl",
        text=met_s["Accuracy_%"].apply(lambda v: f"{v:.2f}%"),
    )
    fig_mod.update_layout(
        yaxis_title="",
        xaxis_title="Forecast Accuracy (%)",
        xaxis=dict(range=[max(0, met_s["Accuracy_%"].min() - 10), 100]),
        showlegend=False,
        coloraxis_showscale=False,
        height=360,
    )
    st.plotly_chart(fig_mod, use_container_width=True)

# ---------- TABS: DETAILED TABLES ----------
tab1, tab2 = st.tabs(["📊 Detailed Forecast Table", "🧪 Model Benchmarking Metrics"])

with tab1:
    display_fc = fc_s[["date", pred_col, low_col, high_col]].copy()
    display_fc["date"] = display_fc["date"].dt.strftime("%Y-%m-%d")
    display_fc.columns = ["Date", f"Predicted {y_label}", "Lower Bound (95%)", "Upper Bound (95%)"]
    st.dataframe(display_fc, use_container_width=True, hide_index=True)

with tab2:
    st.dataframe(
        met_s[["model", "MAE", "RMSE", "MAPE_%", "Accuracy_%", "Peak_Error_%"]],
        use_container_width=True,
        hide_index=True,
    )