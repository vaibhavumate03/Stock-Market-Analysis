import requests
import pandas as pd

API_KEY = "FSFANYZS23X3TU1J"
symbol = "RELIANCE.BSE"
url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}&datatype=csv'


response = requests.get(url)

with open('data/reliance_daily.csv', 'wb') as f:
    f.write(response.content)

print("Daily stock data fetched and saved successfully!")