import pandas as pd

# Load Excel file
df = pd.read_excel('data/online_retail.xlsx')

# Preview data
print("First 5 rows:")
print(df.head())
