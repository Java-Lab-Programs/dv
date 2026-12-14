# Experiment 03

## Problem Statement
Build a Python-based time series analysis and forecasting system that loads and visualizes a time series dataset to identify trends, seasonality, and patterns, handles missing values and performs resampling operations, and generates forecasts using moving average or exponential smoothing.

## Technology Used
- Python (`pandas`, `matplotlib`)

## Required Dataset
- **`sales.csv`** *(not included in the lab manual; must be placed in the same directory as `Program.py`)*
  - Expected columns: `Date` (date/time values) and `Sales` (numeric values).

## Source Code
See [Program.py](./Program.py).

## How to Run
```bash
python3 Program.py
```

## Expected Outcome
- A line plot titled **"Sales Trend and Moving Average"** comparing `Monthly Sales` and `3-Month Moving Average` over `Date` vs `Sales`.
- Console output showing the next-period forecast:
```text
Next-period forecast: 225.0
```
