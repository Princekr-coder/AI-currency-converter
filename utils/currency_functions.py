import requests

def convert_currency(source, target, amount):
    url = f"https://api.frankfurter.app/latest?from={source}&to={target}"
    response = requests.get(url)

    if response.status_code != 200:
        raise ValueError("API error: " + response.text)

    data = response.json()

    if 'rates' in data and target in data['rates']:
        rate = data['rates'][target]
        return amount * rate
    else:
        raise ValueError("Target currency not found")


def convert_to_usd(source, amount):
    return convert_currency(source, "USD", amount)
