import pandas as pd

history = pd.read_csv("data/history.csv")
counts = history.groupby("employee_id")["job_id"].nunique()
print(counts[counts >= 2].index.to_list())
