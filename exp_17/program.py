import pandas as pd

df = pd.DataFrame({
    "school": ["S1", "S2", "S1", "S2", "S1", "S2"],
    "class": ["A", "B", "A", "A", "B", "B"],
    "name": ["Dev", "Asha", "Raj", "Ravi", "Tara", "Neha"],
    "age": [13, 15, 14, 13, 15, 14]
})
print(df.groupby("school")["age"].agg(["mean", "min", "max"]))
