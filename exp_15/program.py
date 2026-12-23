import pandas as pd

df = pd.DataFrame({
    "name": ["Asha", "Tara", "Dev", None, "Ravi"],
    "age": [19, None, 22, None, 20],
    "score": [88, None, None, 84, 91]
})
print(df[df.isna().sum(axis=1) >= 2])
