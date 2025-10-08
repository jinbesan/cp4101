import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to the database
conn = sqlite3.connect('us_macro_2020_2025.db')
cursor = conn.cursor()

# Load data from the macro_data table
query = "SELECT * FROM macro_data WHERE indicator = 'REAL_GDP'"
df = pd.read_sql_query(query, conn)
conn.close()

# Rename columns for clarity
df.columns = ['indicator', 'date', 'value']

# Convert date to datetime format and sort
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')

# Plot GDP over time
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['value'], marker='o')
plt.title('US Real GDP Over Time')
plt.xlabel('Date')
plt.ylabel('GDP (Billion USD)')
plt.grid(True)
plt.tight_layout()
#plt.show()
# Save the plot
plt.savefig('us_real_gdp.png')
