# Data-Driven Forecasting & Peak Demand Prediction for Afficionado Coffee Roasters

## 1. Abstract
Retail coffee demand exhibits pronounced intraday and store-level volatility driven by morning commuter rushes, varying basket sizes, and shifting location dynamics. This study builds an end-to-end predictive forecasting framework for **Afficionado Coffee Roasters** using **149,116 point-of-sale transactions** recorded across three New York City locations (**Astoria**, **Hell's Kitchen**, and **Lower Manhattan**) over **181 consecutive days (January 1 – June 30, 2025)**. We engineer time-based lag and rolling features and benchmark four forecasting models—**Naive**, **7-Day Moving Average**, **Exponential Smoothing (Holt-Winters)**, and **Gradient Boosting Regression**—on a strict chronological 30-day holdout set. Results demonstrate that **Gradient Boosting** consistently outperforms baseline and statistical models across all stores, achieving **88.77% accuracy** at Lower Manhattan, **87.04%** at Astoria, and **86.24%** at Hell's Kitchen, while substantially reducing peak-day forecast error.

---

## 2. Background & Problem Statement
Coffee retail operations face asymmetric costs:
- **Overestimating demand** increases perishable inventory waste (milk, bakery, brewed coffee).
- **Underestimating demand** causes stockouts, long queues during peak hours, and lost revenue.

Historically, staffing and procurement decisions relied on intuition rather than quantitative forecasts. This project addresses three core operational questions:
1. How much revenue and unit volume will each store generate over the next 1–30 days?
2. When does hourly demand peak across each store?
3. Which forecasting model delivers the lowest overall and peak-period error?

---

## 3. Dataset Overview & Preprocessing
- **Raw Dataset:** `Afficionado Coffee Roasters.xlsx` (`Transactions` sheet)
- **Scale:** 149,116 rows × 11 columns | **0 missing values** | **0 duplicates**
- **Total Revenue:** $698,812.33 | **Total Units Sold:** 214,470
- **Product Categories:** 9 categories (Top 3 by volume: Coffee `58,416`, Tea `45,449`, Bakery `22,796`)
- **Date Reconstruction Note:** The raw dataset contains `year` (`2025`) and `transaction_time` (`HH:MM:SS`) without an explicit calendar date column. Inspecting chronological time resets in `transaction_id` order revealed **180 exact resets**, mapping cleanly to **181 consecutive days (Jan 1 – Jun 30, 2025)**.

### Store-Level Daily Averages
| Store Location | Store ID | Avg Daily Transactions | Avg Daily Units | Avg Daily Revenue ($) |
|---|---:|---:|---:|---:|
| Astoria | 3 | 279.55 | 392.22 | $1,283.12 |
| Hell's Kitchen | 8 | 280.30 | 396.34 | $1,306.69 |
| Lower Manhattan | 5 | 263.99 | 396.36 | $1,271.03 |

---

## 4. Exploratory Data Analysis & Peak Demand Insights
- **Synchronized Morning Rush:** All three stores experience a sharp demand surge between **7:00 AM and 10:59 AM**, peaking precisely at **10:00 AM**:
  - **Hell's Kitchen:** `54.55` avg units/hour
  - **Lower Manhattan:** `52.22` avg units/hour
  - **Astoria:** `40.82` avg units/hour
- **Basket Size Dynamics:** Lower Manhattan records fewer daily transactions (`263.99`) than Astoria (`279.55`) and Hell's Kitchen (`280.30`), yet matches Hell's Kitchen in total units sold (`396.36`), indicating higher average units per order.

---

## 5. Methodology & Feature Engineering
1. **Time-Series Aggregation:** Built continuous `Daily × Store` (`543` rows), `Hourly × Store` (`8,145` rows covering 6 AM–8 PM), and `Daily × Category` (`3,687` rows) tables.
2. **Feature Engineering (for Gradient Boosting):**
   - Calendar features: `dayofweek`, `is_weekend`
   - Autoregressive lags: `lag_1`, `lag_7`, `lag_14`
   - Rolling averages (strictly shifted to prevent leakage): `roll_3`, `roll_7`
3. **Validation Strategy:** Strict chronological split using the **final 30 days** per store as the out-of-sample test set.
4. **Evaluation Metrics:**
   - **MAE** & **RMSE** (absolute and large-error penalties)
   - **MAPE (%)** & **Accuracy (%) = $100\% - \text{MAPE}$**
   - **Peak Error Rate (%):** Mean absolute percentage error on the top 20% highest-demand days.

---

## 6. Model Benchmarking Results (30-Day Holdout Set)

| Store Location | Model | MAE ($) | RMSE ($) | MAPE (%) | Accuracy (%) | Peak Error (%) |
|---|---|---:|---:|---:|---:|---:|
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

## 7. Key Recommendations
1. **Peak-Hour Staffing Alignment:** Concentrate barista capacity and pre-brewed inventory between **7:00 AM and 11:00 AM**, especially at **Hell's Kitchen** (`54.55` units/hr peak at 10 AM).
2. **Store-Specific Procurement:** Shift from uniform daily orders to store-level forecasts driven by **Gradient Boosting**, which improved **Hell's Kitchen** accuracy by **+12.92 percentage points** over the Naive baseline.
3. **Uncertainty-Aware Inventory Buffering:** Use the 95% prediction intervals exposed in the interactive **Streamlit dashboard** to plan safety stock for perishable bakery and dairy items.

---

## 8. Conclusion
This project transforms Afficionado Coffee Roasters from reactive, historical reporting to proactive, location-specific demand forecasting. Combining lag-engineered **Gradient Boosting** models with an interactive **Streamlit + Plotly** analytics application equips store managers with actionable forecasts, hourly demand heatmaps, and uncertainty bounds.