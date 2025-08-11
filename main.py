from database import init_db
from portfolio import add_asset, remove_asset, display_portfolio_summary
from data_handler import export_portfolio_to_csv, import_portfolio_from_csv, backup_portfolio_to_json
import pandas as pd
import time
import os

def main_menu():
    print("\n--- Crypto Portfolio Tracker ---")
    print("1. Add a new crypto asset")
    print("2. Remove a crypto asset")
    print("3. View portfolio summary")
    print("4. Export portfolio to CSV")
    print("5. Import portfolio from CSV")
    print("6. Backup portfolio to JSON")
    print("7. Exit")
    
    choice = input("Enter your choice: ")
    return choice

def main():
    # Ensure the database tables are created
    init_db()
    
    while True:
        choice = main_menu()

        if choice == '1':
            symbol = input("Enter coin symbol (e.g., BTC): ").upper()
            try:
                quantity = float(input("Enter quantity: "))
                purchase_price = float(input("Enter purchase price per unit: "))
                add_asset(symbol, quantity, purchase_price)
            except ValueError:
                print("Invalid input. Please enter numbers for quantity and price.")

        elif choice == '2':
            symbol = input("Enter coin symbol to remove: ").upper()
            remove_asset(symbol)

        elif choice == '3':
            # This function automatically recalculates and displays the portfolio
            display_portfolio_summary()

        elif choice == '4':
            df = display_portfolio_summary()
            if not df.empty:
                export_portfolio_to_csv(df.to_dict('records'))

        elif choice == '5':
            print("This function will overwrite your current portfolio. Proceed with caution.")
            confirm = input("Are you sure you want to import data? (y/n): ")
            if confirm.lower() == 'y':
                imported_data = import_portfolio_from_csv()
                if imported_data:
                    # Clear existing assets and add imported ones
                    # This is a simplified approach; a real app might handle merges
                    db = SessionLocal()
                    db.query(Asset).delete()
                    for row in imported_data:
                        add_asset(row['coin_symbol'], float(row['quantity']), float(row['purchase_price']))
                    db.close()
                    print("Portfolio updated from CSV.")
                else:
                    print("Import failed.")

        elif choice == '6':
            df = display_portfolio_summary()
            if not df.empty:
                backup_portfolio_to_json(df.to_dict('records'))

        elif choice == '7':
            print("Exiting application. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

        time.sleep(2)  # Pause for 2 seconds before showing the menu again

if __name__ == "__main__":
    main()