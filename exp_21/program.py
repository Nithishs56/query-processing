import pandas as pd

df = pd.DataFrame({"text": ["Data Science", "big data", "metadata", "PYTHON"]})
df["swapped"] = df["text"].str.swapcase()
print(df.to_string(index=False))
