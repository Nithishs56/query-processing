import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv("data/alphabet.csv", parse_dates=["date"])
october = df.set_index("date").loc["2016-10"]
october[["open", "high", "low", "close"]].plot(figsize=(9, 5), rot=30)
plt.legend(ncol=4)
plt.xlabel("Trading date")
plt.ylabel("Price (USD)")
plt.title("Alphabet stock trends in October 2016")
plt.tight_layout()
plt.show()
