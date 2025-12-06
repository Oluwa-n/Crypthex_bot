#handling all scanning api key calls
# our gateway to analysis services

#starting with coingecko

import requests

# scanning coingecko for coin data
def coingecko_trending_coins():
    url = "https://api.coingecko.com/api/v3/search/trending"
    
    try:
        response = requests.get(url)
        data = response.json()
        return data
    except Exception as e:
        return {"error": str(e)}


# scanning coinmarketcap for coin data
def coinmarketcap_trending_coins():
    url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest"
    headers = {
        "X-CMC_PRO_API_KEY":  'f2691cc5e88f4645be6311202b24b1ba'
    }
    params = {
        "start": "1",
        "limit": "5",              # Top 5 coins
        "convert": "USD",
        "sort": "percent_change_24h"
    }
    
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()  # Raise error if HTTP status != 200
        data = response.json()
        return data.get('data', [])
    except Exception as e:
        return {"error": str(e)}