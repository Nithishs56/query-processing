import pandas as pd

jobs = pd.read_csv("data/jobs.csv")
print(jobs.sort_values("job_title", ascending=False).to_string(index=False))
