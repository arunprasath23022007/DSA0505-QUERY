import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("alphabet_stock_data.csv", sep="\t")

df.columns = df.columns.str.strip()

df["Date"] = pd.to_datetime(df["Date"])

data = df[(df["Date"] >= "2020-01-01") &
          (df["Date"] <= "2020-12-31")]

plt.plot(data["Date"], data["Close"])

plt.xlabel("Date")
plt.ylabel("Stock Price")
plt.title("Alphabet Inc. Stock Prices")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
