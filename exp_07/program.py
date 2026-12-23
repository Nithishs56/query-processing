import pandas as pd

sales = pd.read_csv("data/sales_data.csv")
table = sales.pivot_table(index="item", values="amount", aggfunc=["min", "max"])
print(table)
