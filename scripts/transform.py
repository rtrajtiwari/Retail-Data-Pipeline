import pandas as pd

# Load Excel file
df = pd.read_excel('data/online_retail.xlsx')

# Strip any extra spaces in column names
df.columns = df.columns.str.strip()

# Drop missing values
df.dropna(inplace=True)

# Convert InvoiceDate to datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

# Corrected: Use 'Price' instead of 'UnitPrice'
df['Revenue'] = df['Quantity'] * df['Price']

# Save the cleaned data
df.to_csv('data/cleaned_sales.csv', index=False)

print("✅ Cleaned data saved to data/cleaned_sales.csv")
