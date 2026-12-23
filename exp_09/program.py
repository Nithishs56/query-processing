import pandas as pd

sales = pd.read_csv("data/sales_data.csv")
table = sales.pivot_table(
    index=["region", "manager", "salesperson"],
    values="amount", aggfunc="sum"
)
print(table)
