import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv('data/cleaned_sales.csv')

# Clean column names just in case
df.columns = df.columns.str.strip()

# Convert to datetime (if not already parsed)
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

# Group by month
monthly_revenue = df.groupby(df['InvoiceDate'].dt.month)['Revenue'].sum()

# Plot
monthly_revenue.plot(kind='bar', title='Monthly Revenue')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.tight_layout()
plt.savefig('visuals/monthly_revenue.png')

print("✅ Plot saved as visuals/monthly_revenue.png")
