# Executive Summary: Afficionado Coffee Roasters Demand Forecasting

## Overview
This project delivers a data-driven **demand forecasting and peak-period prediction system** for **Afficionado Coffee Roasters** across three New York City locations (**Astoria**, **Hell's Kitchen**, and **Lower Manhattan**), based on **149,116 transactions** ($698,812.33 total revenue, 214,470 units sold) over **181 days (Jan–Jun 2025)**.

## Key Findings
- **Strong Model Performance:** **Gradient Boosting Regression** outperformed Naive, 7-Day Moving Average, and Exponential Smoothing baselines at every store:
  - **Lower Manhattan:** **88.77% accuracy** (Peak Error: `13.63%`)
  - **Astoria:** **87.04% accuracy** (Peak Error: `15.49%`)
  - **Hell's Kitchen:** **86.24% accuracy** (Peak Error: `22.46%` — nearly doubling accuracy improvement over the Naive baseline's `73.32%`)
- **Synchronized Morning Peak:** All three stores peak sharply at **10:00 AM** during the **7:00–10:59 AM** rush (`54.55` units/hr at Hell's Kitchen, `52.22` at Lower Manhattan, `40.82` at Astoria).
- **Top Revenue Drivers:** Coffee (`58,416` units), Tea (`45,449` units), and Bakery (`22,796` units) dominate sales volume.

## Business Impact & Recommendations
1. **Optimize Shift Scheduling:** Align peak barista shifts to the 7–11 AM rush window at each location, reducing wait times and idle afternoon labor.
2. **Reduce Inventory Waste:** Order perishable dairy and bakery items using store-specific forecasts and 95% confidence bounds rather than flat historical averages.
3. **Adopt Live Analytics:** Use the deployed **Streamlit + Plotly dashboard** to adjust forecast horizons (1–30 days), toggle between Revenue and Unit projections, and monitor hourly demand heatmaps.

## Deliverables
- **Data & Modeling Notebooks:** `01_EDA_and_TimeSeries.ipynb`, `02_Feature_Engineering_and_Modeling.ipynb`
- **Interactive Dashboard:** `dashboard/app.py` (Store selector, horizon slider, Revenue/Quantity toggle, 95% prediction intervals, Day×Hour heatmap, model comparison)
- **Documentation:** `reports/Research_Paper.md` & `reports/Executive_Summary.md`