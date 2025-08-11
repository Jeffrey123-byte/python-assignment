import requests
import json
import csv
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

CRYPTO_API_KEY = os.getenv("CRYPTO_API_KEY")

def get_crypto_price(coin_symbol):
    # Mock price update function. In a real-world app, you'd use an API.
    # For now, let's assume a simple API response.
    # To use a real API like CoinGecko, you would format your request like this:
    # url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_symbol.lower()}&vs_currencies=usd"
    # response = requests.get(url)
    # data = response.json()
    # if data and coin_symbol.lower() in data:
    #     return data[coin_symbol.lower()]['usd']

    # Mock Data for BTC, ETH, and ADA
    mock_prices = {
        "BTC": 65000.00,
        "ETH": 3500.00,
        "ADA": 0.45
    }
    return mock_prices.get(coin_symbol.upper())

def save_transaction_log(log_entry):
    with open("transactions.txt", "a") as f:
        f.write(f"{log_entry}\n")

def export_portfolio_to_csv(portfolio_data, filename="portfolio.csv"):
    if not portfolio_data:
        print("Portfolio is empty. No data to export.")
        return

    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ['coin_symbol', 'quantity', 'purchase_price', 'current_price', 'current_value', 'profit_loss']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(portfolio_data)
    print(f"Portfolio exported to {filename}")

def import_portfolio_from_csv(filename="portfolio.csv"):
    # This is a basic import and may need more robust error handling
    # for a production-level application.
    portfolio = []
    try:
        with open(filename, 'r', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                portfolio.append(row)
        print(f"Portfolio imported from {filename}")
        return portfolio
    except FileNotFoundError:
        print(f"Error: The file {filename} was not found.")
        return []

def backup_portfolio_to_json(portfolio_data, filename=f"portfolio_backup_{datetime.now().strftime('%Y-%m-%d')}.json"):
    with open(filename, 'w') as json_file:
        # The default=str is important for handling datetime objects
        json.dump(portfolio_data, json_file, indent=4, default=str)
    print(f"Portfolio backup saved to {filename}")