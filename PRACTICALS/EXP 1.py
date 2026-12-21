import pandas as pd

df = pd.read_csv(
    r"C:\Users\arunp\OneDrive\Documents\DSA0505 QUERY PRO\employee.csv",
    sep='\t'
)

print("Employee Details:")
print(df)

dept = df.drop_duplicates(subset=['DEPARTMENT_ID'])

print("\nDistinct Department IDs:")
print(dept['DEPARTMENT_ID'])
