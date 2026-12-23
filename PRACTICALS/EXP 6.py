import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("alphabet_stock_data.csv", sep="\t")

df.columns = df.columns.str.strip()

df["Date"] = pd.to_datetime(df["Date"])

data = df[(df["Date"] >= "2020-01-01") &
          (df["Date"] <= "2020-12-31")]

plt.scatter(data["Volume"], data["Close"])

plt.xlabel("Trading Volume")
plt.ylabel("Stock Price")
plt.title("Alphabet Inc. Stock Analysis")

plt.show()
