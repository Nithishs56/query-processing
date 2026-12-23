import pandas as pd

df = pd.DataFrame({
    "school": ["S1", "S2", "S1", "S2", "S1", "S2"],
    "class": ["A", "B", "A", "A", "B", "B"],
    "name": ["Dev", "Asha", "Raj", "Ravi", "Tara", "Neha"],
    "age": [13, 15, 14, 13, 15, 14]
})
groups = df.groupby("school")
print(type(groups))
for key, group in groups:
    print(key)
    print(group.to_string(index=False))
