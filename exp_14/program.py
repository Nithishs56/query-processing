import pandas as pd

df = pd.DataFrame({
    "city": ["Chennai", "?", "  ", "Pune", "N/A"],
    "grade": ["A", "unknown", "B", "-", ""]
})
clean = df.replace(r"(?i)^\s*(?:unknown|n/a|[?-])?\s*$", pd.NA, regex=True)
print(clean)
