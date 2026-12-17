import os
import sys

import requests

# Read the key from an environment variable so it never ends up on GitHub
API_KEY = os.environ.get("COINCAP_API_KEY", "YourApiKey")
URL = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"


def main():
    n = get_amount(sys.argv)
    price = get_price()
    print(f"${n * price:,.4f}")


def get_amount(argv):
    """Return the number of Bitcoins from the command line, or exit with an error."""
    if len(argv) < 2:
        sys.exit("Missing command-line argument")
    try:
        return float(argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")


def get_price():
    """Query CoinCap and return the current price of one Bitcoin in USD."""
    try:
        response = requests.get(URL)
        response.raise_for_status()
        return float(response.json()["data"]["priceUsd"])
    except (requests.RequestException, KeyError, ValueError):
        sys.exit("Could not get the Bitcoin price")


if __name__ == "__main__":
    main()
