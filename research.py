import pandas as pd
import matplotlib.pyplot as plt

file_path = {
  "P_minus_2" : "data_round_1/prices_round_1_day_-2.csv",
  "P_minus_1" : "data_round_1/prices_round_1_day_-1.csv",
  "P_0" : "data_round_1/prices_round_1_day_0.csv",
  "trades_minus_2" : "data_round_1/trades_round_1_day_-2.csv",
  "trades_minus_1" : "data_round_1/trades_round_1_day_-1.csv",
  "trades_0" : "data_round_1/trades_round_1_day_0.csv"
}

prices = {
  "P_minus_2" : pd.read_csv(file_path["P_minus_2"], sep=";"),
  "P_minus_1" : pd.read_csv(file_path["P_minus_1"], sep=";"),
  "P_0" : pd.read_csv(file_path["P_0"], sep=";")
}

trades = {
  "trades_minus_2" : pd.read_csv(file_path["trades_minus_2"], sep=";"),
  "trades_minus_1" : pd.read_csv(file_path["trades_minus_1"], sep=";"),
  "trades_0" : pd.read_csv(file_path["trades_0"], sep=";")
}

all_prices = pd.concat(prices.values(), ignore_index=True)
all_trades = pd.concat(trades.values(), ignore_index=True)

print(all_prices["product"].unique()) # products list
print(all_prices.shape)

def plot_time_series(product):
  df = all_prices[all_prices["product"] == product]
  df = df.sort_values("timestamp")
  print(df.shape)

  df["ma_50"] = df["mid_price"].rolling(50).mean()
  df["ma_200"] = df["mid_price"].rolling(200).mean()
  df_sampled = df.iloc[::sample_nb] 

  plt.figure(figsize=(14, 6))

  plt.plot(df_sampled["timestamp"], df_sampled["mid_price"], alpha=0.4, label="Price")
  plt.plot(df_sampled["timestamp"], df_sampled["ma_50"], label="MA 50")
  plt.plot(df_sampled["timestamp"], df_sampled["ma_200"], label="MA 200")

  plt.ylim(lim.get(product))
  plt.xlabel("Time")
  plt.ylabel("Price")
  plt.legend()
  plt.grid(True)

  plt.show()

lim = {
  "INTARIAN_PEPPER_ROOT": (10000, 14000),
  "ASH_COATED_OSMIUM": (9500, 10500)
}
sample_nb = 10 # mettre 200 pour pepper root c'est pas mal
product = "INTARIAN_PEPPER_ROOT"
plot_time_series(product)
product = "ASH_COATED_OSMIUM"
plot_time_series(product)