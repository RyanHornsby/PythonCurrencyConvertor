import requests

## Uses a free API to get conversion rates
def getConversion(convertFrom):
    url = f"https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/{convertFrom}.json"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data[convertFrom]
    else:
        return f"Error code returned: {response.status_code}"