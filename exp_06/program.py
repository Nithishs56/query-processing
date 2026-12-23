import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv("data/alphabet.csv", parse_dates=["date"])
start, end = "2016-10-03", "2016-10-14"
days = df.loc[df.date.between(start, end)].copy()
days["day"] = days.date.dt.strftime("%d %b")
days.plot.scatter(x="volume", y="close", s=80, color="teal")
plt.xlabel("Shares traded")
plt.ylabel("Close (USD)")
plt.title("Alphabet | 3–14 October 2016")
plt.tight_layout()
plt.show()
