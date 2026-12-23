import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv("data/alphabet.csv", parse_dates=["date"])
start, end = "2016-10-03", "2016-10-14"
days = df.loc[df.date.between(start, end)].copy()
days["day"] = days.date.dt.strftime("%d %b")
days.plot.bar(x="day", y="volume", legend=False, rot=35, color="teal")
plt.xlabel("Trading day, 2016")
plt.ylabel("Shares traded")
plt.title("Alphabet trading volume")
plt.tight_layout()
plt.show()
