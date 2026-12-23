import pandas as pd

df = pd.read_csv("jobs.csv", sep="\t")

result = df.sort_values("job_title", ascending=False)

print(result)
