import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
df = pd.DataFrame(rng.normal(size=(10, 4)), columns=list("ABCD")).round(2)

def sign_color(value):
    return "color: red" if value < 0 else "color: black"

styled = df.style.format("{:.2f}").map(sign_color)
if "get_ipython" in globals():
    from IPython.display import display
    display(styled)
else:
    styled.to_html("styled.html")
    print("Open styled.html to see the result.")
