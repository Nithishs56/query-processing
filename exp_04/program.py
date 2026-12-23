import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv("data/alphabet.csv", parse_dates=["date"])
start, end = "2016-10-03", "2016-10-14"
days = df.loc[df.date.between(start, end)].copy()
days["day"] = days.date.dt.strftime("%d %b")
days.plot(x="day", y="close", marker="o", legend=False, rot=35)
plt.xlabel("Trading day, 2016")
plt.ylabel("Close (USD)")
plt.title("Alphabet closing prices")
plt.tight_layout()
plt.show()
