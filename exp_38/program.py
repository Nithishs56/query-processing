import pandas as pd

records = {
    "name": ["Dev", "Asha", "Raj", "Tara", "Neha"],
    "age": [20, 21, 20, 19, 21],
    "score": [85, 91, 76, 88, 93]
}
df = pd.DataFrame(records, index=["a", "b", "c", "d", "e"])
print(df)
