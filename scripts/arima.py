import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

# Connect to the database
conn = sqlite3.connect('us_macro_2020_2025.db')

# Read GDP data
query = "SELECT * FROM macro_data WHERE indicator = 'REAL_GDP'"
df = pd.read_sql_query(query, conn)
conn.close()

# Preprocess
df.columns = ['indicator', 'date', 'value']
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')
df.set_index('date', inplace=True)

# Train ARIMA model
model = ARIMA(df['value'], order=(1, 1, 1))
fitted_model = model.fit()

# Forecast the next 4 periods
forecast_steps = 4
forecast = fitted_model.forecast(steps=forecast_steps)

# Build forecast date index
last_date = df.index[-1]
forecast_dates = pd.date_range(start=last_date, periods=forecast_steps + 1, freq='YS')[1:]

# Plot original data and forecast
plt.figure(figsize=(10, 6))
plt.plot(df.index, df['value'], label='Historical GDP', marker='o')
plt.plot(forecast_dates, forecast, label='Forecast', marker='x', linestyle='--')
plt.title('ARIMA Forecast of US Real GDP')
plt.xlabel('Date')
plt.ylabel('GDP (Billion USD)')
plt.legend()
plt.grid(True)
plt.tight_layout()
#plt.show()
plt.savefig('arima_forecast.png')