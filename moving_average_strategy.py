import pandas as pd
import yfinance as yf

# Download stock data
data = yf.download("RELIANCE.NS", start="2023-01-01", end="2024-01-01")

# Calculate moving averages
data["MA20"] = data["Close"].rolling(20).mean()
data["MA50"] = data["Close"].rolling(50).mean()

# Generate signals
data["Signal"] = 0
data.loc[data["MA20"] > data["MA50"], "Signal"] = 1
data.loc[data["MA20"] < data["MA50"], "Signal"] = -1

# Calculate returns
data["Market_Return"] = data["Close"].pct_change()
data["Strategy_Return"] = data["Signal"].shift(1) * data["Market_Return"]

# Performance
cumulative_return = (1 + data["Strategy_Return"]).cumprod()

print("Final Strategy Return:", cumulative_return.iloc[-1])
