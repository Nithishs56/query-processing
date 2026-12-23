import pandas as pd

df = pd.read_csv("data/world_alcohol.csv")
print("Rows and columns:", df.shape)
print("Columns:", df.columns.tolist())
