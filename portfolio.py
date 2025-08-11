import pandas as pd
import numpy as np
from database import SessionLocal, Asset, init_db
from data_handler import get_crypto_price, save_transaction_log

def add_asset(coin_symbol, quantity, purchase_price):
    db = SessionLocal()
    new_asset = Asset(coin_symbol=coin_symbol, quantity=quantity, purchase_price=purchase_price)
    db.add(new_asset)
    db.commit()
    db.close()
    log_entry = f"Added {quantity} of {coin_symbol} at ${purchase_price} per unit."
    save_transaction_log(log_entry)
    print(f"Asset '{coin_symbol}' added to portfolio.")

def remove_asset(coin_symbol):
    db = SessionLocal()
    asset_to_remove = db.query(Asset).filter_by(coin_symbol=coin_symbol).first()
    if asset_to_remove:
        db.delete(asset_to_remove)
        db.commit()
        log_entry = f"Removed all holdings of {coin_symbol}."
        save_transaction_log(log_entry)
        print(f"Asset '{coin_symbol}' removed from portfolio.")
    else:
        print(f"Asset '{coin_symbol}' not found in portfolio.")
    db.close()

def calculate_portfolio_value():
    db = SessionLocal()
    assets = db.query(Asset).all()
    portfolio_data = []

    for asset in assets:
        current_price = get_crypto_price(asset.coin_symbol)
        if current_price is not None:
            current_value = current_price * asset.quantity
            initial_value = asset.purchase_price * asset.quantity
            profit_loss = current_value - initial_value

            portfolio_data.append({
                "coin_symbol": asset.coin_symbol,
                "quantity": asset.quantity,
                "purchase_price": asset.purchase_price,
                "current_price": current_price,
                "current_value": current_value,
                "profit_loss": profit_loss
            })
    db.close()
    return pd.DataFrame(portfolio_data)

def display_portfolio_summary():
    df = calculate_portfolio_value()
    if df.empty:
        print("Portfolio is empty.")
        return

    total_value = df['current_value'].sum()
    total_profit_loss = df['profit_loss'].sum()
    
    # Calculate portfolio allocation using NumPy
    df['allocation'] = (df['current_value'] / total_value) * 100
    
    print("\n--- Current Portfolio Holdings ---")
    print(df[['coin_symbol', 'quantity', 'current_price', 'current_value', 'profit_loss']].to_string(index=False))

    print("\n--- Portfolio Summary ---")
    print(f"Total Portfolio Value: ${total_value:,.2f}")
    print(f"Total Profit/Loss: ${total_profit_loss:,.2f}")
    print("\n--- Portfolio Allocation ---")
    print(df[['coin_symbol', 'allocation']].to_string(index=False))

    # Example of a more complex calculation using numpy/pandas
    average_cost = np.average(df['purchase_price'], weights=df['quantity'])
    print(f"\nAverage Portfolio Purchase Price (weighted): ${average_cost:,.2f}")
    
    return df