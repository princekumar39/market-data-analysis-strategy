# 📊 Market Data Analysis & Strategy Evaluation

Market data analysis and evaluation of simple trading strategies using free resources and Python.

---

## 📌 Project Overview

This project focuses on analyzing historical stock market data to understand price behavior, volatility patterns, and momentum signals. The objective is to study how simple technical indicators can help identify potential entry and exit points in financial markets.

The analysis is performed using historical **OHLC (Open, High, Low, Close)** market data. By applying statistical indicators and studying price movements, the project explores how trading strategies behave under different market conditions.

The goal of this research is not to build automated trading systems but to develop a deeper understanding of **market dynamics, trend behavior, and risk-reward characteristics** in financial markets.

---

## 🎯 Objective

The main objectives of this project are:

- Study historical market price movements  
- Analyze trend formation and momentum behavior  
- Evaluate simple trading strategies  
- Understand risk and return characteristics  
- Observe how indicators respond during different market phases  

This project provides insights into how **quantitative analysis can assist in data-driven decision making** in financial markets.

---

## 📂 Data Source

The analysis is based on historical equity market data collected from publicly available sources such as:

- NSE India historical data  
- Yahoo Finance  

The dataset contains the following fields:

- Date  
- Open Price  
- High Price  
- Low Price  
- Close Price  
- Trading Volume  

These variables are commonly used to perform **technical and statistical analysis of financial markets**.

---

## 📈 Indicators Studied

### 1️⃣ Moving Average

Moving averages help smooth price data and identify the **overall trend direction**.

Two types of averages were analyzed:

- Short Term Moving Average  
- Long Term Moving Average  

Interpretation:

- Short MA > Long MA → **Potential Bullish Momentum**  
- Short MA < Long MA → **Potential Bearish Momentum**

---

### 2️⃣ Relative Strength Index (RSI)

RSI is a momentum indicator used to identify **overbought and oversold conditions**.

Typical RSI levels:

- RSI > 70 → **Overbought condition**  
- RSI < 30 → **Oversold condition**

---

### 3️⃣ Volatility Analysis

Volatility analysis helps understand how rapidly prices move over time.

Key observations include:

- High volatility during major market movements  
- Low volatility during consolidation phases  

Understanding volatility is important for assessing **risk exposure and strategy performance**.

---

## 📊 Strategy Evaluation

Example strategy studied:

### Moving Average Crossover Strategy

Trading signals occur when two moving averages cross.

**Buy Signal**

Short-term moving average crosses above the long-term moving average.

**Sell Signal**

Short-term moving average crosses below the long-term moving average.

---

## ⚠️ Risk Metrics Considered

### 📉 Drawdown

Drawdown measures the **maximum decline from a peak value** before recovery.

### 📊 Win-Loss Ratio

Compares the number of **profitable trades vs losing trades**.

### 💰 Profit & Loss Tracking

Tracks strategy performance to understand **risk-reward balance**.

---

## 📌 Key Observations

Important insights from the analysis:

- Markets exhibit **trending behavior during strong momentum phases**
- Moving averages work well in **clear directional trends**
- RSI helps identify **potential reversal zones**
- Risk management is essential because **market conditions constantly change**

---

## 📚 Learning Outcomes

Through this project the following concepts were explored:

- Financial market data analysis  
- Technical indicators  
- Market trends and volatility  
- Strategy evaluation  
- Risk management in trading  

---

## Strategy Example

Moving Average Crossover

Buy signal → MA20 > MA50  
Sell signal → MA20 < MA50


## 🔧 Tools Used

- Python  
- Pandas  
- NumPy  
- Matplotlib  
- Financial market datasets  

These tools helped perform **data exploration and visualization of market behavior**.

---

## 🚀 Conclusion

Financial markets are complex systems influenced by sentiment, macroeconomic conditions, and trading activity.

Through this project, a structured approach was used to study market behavior using **data-driven analysis and statistical indicators**.

---

## 📎 Future Improvements

Possible extensions include:

- Exploring additional technical indicators  
- Studying multi-asset market behavior  
- Evaluating strategies across different market cycles  
- Applying machine learning techniques for pattern detection
