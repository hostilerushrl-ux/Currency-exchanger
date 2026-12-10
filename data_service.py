from datetime import datetime, timedelta
import numpy as np
import pandas as pd
import requests
import streamlit as st

API_BASE_URL = "".join(["https://", "api.", "frankfurter.dev", "/v2/rates"])

SUPPORTED_CURRENCIES = {
    "USD": "US Dollar (USD)",
    "EUR": "Euro (EUR)",
    "JPY": "Japanese Yen (JPY)",
    "VND": "Vietnamese Dong (VND)",
    "GBP": "British Pound (GBP)",
    "KRW": "South Korean Won (KRW)",
    "SGD": "Singapore Dollar (SGD)",
    "AUD": "Australian Dollar (AUD)",
    "CAD": "Canadian Dollar (CAD)",
    "CNY": "Chinese Yuan (CNY)",
}


@st.cache_data(ttl=3600)
def fetch_historical_rates(
    base: str = "USD", quote: str = "EUR", days: int = 30
) -> pd.DataFrame:
  end_date = datetime.now().date()
  start_date = end_date - timedelta(days=int(days * 1.5) + 5)

  params = {
      "from": start_date.isoformat(),
      "to": end_date.isoformat(),
      "base": base,
      "quotes": quote,
  }

  response = requests.get(API_BASE_URL, params=params, timeout=10)
  response.raise_for_status()

  if not response.text.strip():
    raise ValueError("Empty response from exchange rate server.")

  raw_data = response.json()
  df = pd.DataFrame(raw_data)
  if df.empty:
    return df

  df["date"] = pd.to_datetime(df["date"])
  df = df.sort_values("date").tail(days).reset_index(drop=True)
  return df


def analyze_trend(df: pd.DataFrame) -> dict:
  """Phân tích biến động và ước tính tuyến tính phiên tiếp theo."""
  if len(df) < 2:
    return {}

  latest_rate = float(df["rate"].iloc[-1])
  prev_rate = float(df["rate"].iloc[-2])
  pct_change = ((latest_rate - prev_rate) / prev_rate) * 100

  x = np.arange(len(df))
  y = df["rate"].values
  slope, intercept = np.polyfit(x, y, 1)
  next_day_pred = float(slope * len(df) + intercept)

  trend_key = "up" if slope > 0 else "down"

  return {
      "latest_rate": latest_rate,
      "latest_date": df["date"].iloc[-1].strftime("%Y-%m-%d"),
      "pct_change": pct_change,
      "volatility": float(df["rate"].std()),
      "trend_key": trend_key,
      "next_day_pred": next_day_pred,
  }
