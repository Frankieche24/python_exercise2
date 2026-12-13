import os
import sys

import requests

URL = "https://rest.coincap.io/v3/assets/bitcoin"


def main():
    amount = get_amount(sys.argv)
    price = get_price()
    print(f"${amount * price:,.4f}")


def get_amount(argv):
    """Read the number of bitcoins from the command line."""
    if len(argv) < 2:
        sys.exit("Missing command-line argument")
    if len(argv) > 2:
        sys.exit("Too many command-line arguments")
    try:
        return float(argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")


def get_price():
    """Ask the CoinCap API for the current Bitcoin price in USD."""
    api_key = os.environ.get("COINCAP_API_KEY", "")  # key stays out of the code
    try:
        response = requests.get(URL, params={"apiKey": api_key})
        return float(response.json()["data"]["priceUsd"])  # nested JSON
    except requests.RequestException:
        sys.exit("Could not reach the CoinCap API")
    except (ValueError, KeyError, TypeError):
        sys.exit("Unexpected response from the CoinCap API")


if __name__ == "__main__":
    main()
