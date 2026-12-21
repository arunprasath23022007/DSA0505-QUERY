import pandas as pd

df = pd.read_csv(r"C:\Users\arunp\OneDrive\Documents\DSA0505 QUERY PRO\job_history.csv", sep='\t')

print("Job History Details:")
print(df)

counts = df['EMPLOYEE_ID'].value_counts()

result = counts[counts >= 2]

print("\nEmployee IDs who have done 2 or more jobs:")
print(result.index.tolist())
