# app/services/data_service.py
import requests, os

API_KEY = os.getenv("FMP_API_KEY")

def get_stock_quote(symbol: str):
    url = f"https://financialmodelingprep.com/api/v3/quote/{symbol}?apikey={API_KEY}"
    resp = requests.get(url)
    return resp.json()
def get_historical_data(symbol: str, from_date: str, to_date: str):
    url = f"https://financialmodelingprep.com/api/v3/historical-price-full/{symbol}?from={from_date}&to={to_date}&apikey={API_KEY}"
    resp = requests.get(url)
    return resp.json()