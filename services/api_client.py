import requests

BASE_URL = "https://api.coingecko.com/api/v3"

def get_top_cryptos(vs_currency="usd", per_page=10):
    url = f"{BASE_URL}/coins/markets"
    params = {
        "vs_currency": vs_currency,
        "order": "market_cap_desc",
        "per_page": per_page,
        "page": 1,
        "sparkline": False
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def get_crypto_history(coin_id, days=7, vs_currency="usd"):
    url = f"{BASE_URL}/coins/{coin_id}/market_chart"
    params = {
        "vs_currency": vs_currency,
        "days": days
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()
