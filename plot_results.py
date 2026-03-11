import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("../data/sample_stock_data.csv")

plt.figure(figsize=(10,5))
plt.plot(data["Close"], label="Price")
plt.plot(data["MA20"], label="MA20")
plt.plot(data["MA50"], label="MA50")

plt.legend()
plt.title("Moving Average Strategy")
plt.show()
