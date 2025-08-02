import sqlite3
import pandas as pd

# Load cleaned data
df = pd.read_csv('data/cleaned_sales.csv')

# Connect to SQLite and load data
conn = sqlite3.connect('retail.db')
df.to_sql('sales', conn, if_exists='replace', index=False)

print("Data loaded into SQLite database.")
