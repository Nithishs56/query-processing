import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
df = pd.DataFrame(rng.normal(size=(10, 4)), columns=list("ABCD")).round(2)
df.iloc[1, 2] = np.nan
df.iloc[4, 0] = np.nan
df.iloc[8, 3] = np.nan
styled = df.style.format("{:.2f}").highlight_null(color="gold")
if "get_ipython" in globals():
    from IPython.display import display
    display(styled)
else:
    styled.to_html("styled.html")
    print("Open styled.html to see the result.")
