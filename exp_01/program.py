import pandas as pd

employees = pd.read_csv("data/employees.csv")
print(employees["department_id"].drop_duplicates().sort_values().to_list())
