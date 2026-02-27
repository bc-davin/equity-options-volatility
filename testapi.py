import requests
import pandas as pd
import matplotlib.pyplot as plt
from data_ingestion.alpha_vantage import AlphaVantageSource
# Your API key
api_key = "5EN8ZK0OTULX1RC0"

# Alpha Vantage endpoint and query parameters
df = AlphaVantageSource(symbol="IBM", api_key=api_key, outputsize="compact").fetch()
print(df)
# plot a graph of the data 
df['Close'] = df['Close'].astype(float)
plt.figure(figsize=(10, 5))
plt.plot(df['Date'], df['Close'], label='Close Price')
plt.title('IBM Daily Close Price')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.legend()
plt.grid()
plt.show()

