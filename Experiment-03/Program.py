# Experiment No: 03
# Title: Build a Python-based time series analysis and forecasting system that loads and visualizes a time series dataset to identify trends, seasonality, and patterns, handles missing values and performs resampling operations, and generates forecasts using moving average or exponential smoothing

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv", parse_dates=["Date"], index_col="Date")
df["Sales"] = df["Sales"].interpolate()
monthly = df["Sales"].resample("ME").mean()
plt.plot(monthly, label="Monthly Sales")
plt.plot(monthly.rolling(3).mean(), label="3-Month Moving Average")
plt.title("Sales Trend and Moving Average")
plt.xlabel("Date"); plt.ylabel("Sales")
plt.legend(); plt.grid(alpha=.3); plt.show()
forecast = monthly.rolling(3).mean().iloc[-1]
print("Next-period forecast:", round(forecast, 2))
