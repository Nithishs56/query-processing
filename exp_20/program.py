import pandas as pd

df = pd.DataFrame({"text": ["Data Science", "big data", "metadata", "PYTHON"]})
df["index"] = df["text"].str.lower().str.find("data")
print(df.to_string(index=False))
