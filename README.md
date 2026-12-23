# ☕ Afficionado Coffee Roasters — Demand Forecasting & Peak-Hour Prediction

End-to-end time-series demand forecasting and peak-hour analysis for **Afficionado Coffee Roasters** across 3 NYC stores (**Astoria**, **Hell's Kitchen**, and **Lower Manhattan**), built on **149,116 transactions** (Jan–Jun 2025).

## 🚀 Live Dashboard
**[Open Interactive Streamlit Dashboard](https://afficionado-coffee-forecasting-jdqnopgfneftpheytyqmn9.streamlit.app/)**

Features:
- Store selector (**Astoria**, **Hell's Kitchen**, **Lower Manhattan**)
- Revenue ($) vs. Quantity (Units) toggle & adjustable forecast horizon (1–30 days)
- Historical + future forecast chart with 95% prediction interval bands
- Hourly demand heatmap (Day of Week × Hour of Day)
- Model benchmarking chart & detailed forecast tables

---

## 📊 Key Store Insights (Daily Averages)

| Store Location | Avg Transactions | Avg Units Sold | Avg Revenue ($) | Peak Hour (Avg Qty) |
| :--- | :---: | :---: | :---: | :---: |
| **Astoria** | 279.55 | 392.22 | $1,283.12 | 10:00 AM (40.82) |
| **Hell's Kitchen** | 280.30 | 396.34 | $1,306.69 | 10:00 AM (54.55) |
| **Lower Manhattan** | 263.99 | 396.36 | $1,271.03 | 10:00 AM (52.22) |

- All three stores peak synchronously at **10:00 AM**.
- **Hell's Kitchen** leads in daily revenue and transactions, while **Lower Manhattan** shows a larger average basket size per order.

---

## 🧪 Model Benchmarking (Daily Revenue — Last 30 Days Test Set)

**Gradient Boosting Regressor** (using lag features `t-1`, `t-7`, `t-14`, rolling averages `3D`/`7D`, and calendar indicators) achieved the highest accuracy across all three locations:

| Store Location | Model | MAE ($) | RMSE ($) | MAPE (%) | Accuracy (%) | Peak Error (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Astoria | Naive | 254.31 | 324.76 | 13.24 | 86.76 | 25.40 |
| Astoria | Moving Average (7D) | 253.54 | 324.03 | 13.20 | 86.80 | 25.34 |
| Astoria | Exponential Smoothing | 278.71 | 329.69 | 16.41 | 83.59 | 11.17 |
| **Astoria** | **Gradient Boosting** | **228.08** | **282.49** | **12.96** | **87.04** | **15.49** |
| Hell's Kitchen | Naive | 539.17 | 612.47 | 26.68 | 73.32 | 41.44 |
| Hell's Kitchen | Moving Average (7D) | 485.85 | 563.27 | 23.89 | 76.11 | 38.99 |
| Hell's Kitchen | Exponential Smoothing | 479.67 | 559.14 | 23.59 | 76.41 | 38.77 |
| **Hell's Kitchen** | **Gradient Boosting** | **276.84** | **337.82** | **13.76** | **86.24** | **22.46** |
| Lower Manhattan | Naive | 257.31 | 324.79 | 13.48 | 86.52 | 25.77 |
| Lower Manhattan | Moving Average (7D) | 228.93 | 286.69 | 12.58 | 87.42 | 21.21 |
| Lower Manhattan | Exponential Smoothing | 216.95 | 277.71 | 11.94 | 88.06 | 20.23 |
| **Lower Manhattan** | **Gradient Boosting** | **200.40** | **267.79** | **11.23** | **88.77** | **13.63** |

---

## 🛠️ Tech Stack & Structure
- **Languages & Libraries:** Python, Pandas, NumPy, Scikit-Learn, Statsmodels, Plotly, Streamlit
- **Repository Contents:**
  - `dashboard/` — Interactive Streamlit application
  - `data/` — Cleaned datasets, 30-day forecasts, model metrics, and hourly demand profiles
  - `reports/` — `Research_Paper.md` and `Executive_Summary.md`
  - `requirements.txt` — Deployment dependencies
