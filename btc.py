import requests
import sys

## Input BTC number and check condition
if len(sys.argv) < 2:
    sys.exit("Missing command-line argument")
try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command line argument is not a number")

## Use API key and get requests
my_api_key = "dc3ac96c720433e2c1506733159b66f656eb48a2e854274f8a6f1106415f1c5e"
url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={my_api_key}"

## Get Data Price and convert float
try:    
    response = requests.get(url)
    response.raise_for_status()
    
    result = response.json()
    
    price = result["data"]["priceUsd"]
    price_float = float(price)
    
    amount = n * price_float
    
    print(f"${amount:,.4f}")
except requests.RequestException:
    sys.exit("Service unavailable")

    