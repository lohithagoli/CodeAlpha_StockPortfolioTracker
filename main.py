
import json
import os

FILE_NAME = "portfolio.json"


# Load portfolio data
def load_portfolio():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read portfolio file. Starting empty.")
    return []


# Save portfolio data
def save_portfolio(portfolio):
    with open(FILE_NAME, "w") as file:
        json.dump(portfolio, file, indent=4)


# Add a new stock
def add_stock(portfolio):
    print("\n--- Add Stock ---")

    symbol = input("Enter stock symbol: ").strip().upper()

    if not symbol:
        print("Stock symbol cannot be empty.")
        return

    if any(stock["symbol"] == symbol for stock in portfolio):
        print("This stock already exists. Update its price instead.")
        return

    name = input("Enter company name: ").strip()

    if not name:
        print("Company name cannot be empty.")
        return

    try:
        buy_price = float(input("Enter purchase price (₹): "))
        current_price = float(input("Enter current price (₹): "))
        quantity = int(input("Enter quantity: "))

        if buy_price <= 0 or current_price <= 0 or quantity <= 0:
            print("Prices and quantity must be greater than zero.")
            return

    except ValueError:
        print("Please enter valid numbers.")
        return

    stock = {
        "symbol": symbol,
        "name": name,
        "buy_price": buy_price,
        "current_price": current_price,
        "quantity": quantity
    }

    portfolio.append(stock)
    save_portfolio(portfolio)

    print("Stock added successfully!")


# Display all stocks
def view_portfolio(portfolio):
    print("\n--- My Stock Portfolio ---")

    if not portfolio:
        print("Your portfolio is empty.")
        return

    print("-" * 85)
    print(f"{'Symbol':<10}{'Company':<20}{'Quantity':<10}"
          f"{'Buy Price':<13}{'Current':<13}{'Value':<13}")
    print("-" * 85)

    for stock in portfolio:
        value = stock["current_price"] * stock["quantity"]

        print(
            f"{stock['symbol']:<10}"
            f"{stock['name'][:18]:<20}"
            f"{stock['quantity']:<10}"
            f"₹{stock['buy_price']:<12.2f}"
            f"₹{stock['current_price']:<12.2f}"
            f"₹{value:<12.2f}"
        )

    print("-" * 85)


# Calculate portfolio summary
def portfolio_summary(portfolio):
    print("\n--- Portfolio Summary ---")

    if not portfolio:
        print("No stocks available.")
        return

    total_investment = 0
    current_value = 0

    for stock in portfolio:
        investment = stock["buy_price"] * stock["quantity"]
        value = stock["current_price"] * stock["quantity"]

        total_investment += investment
        current_value += value

    profit_loss = current_value - total_investment

    print(f"Total Investment : ₹{total_investment:.2f}")
    print(f"Current Value    : ₹{current_value:.2f}")
    print(f"Profit/Loss      : ₹{profit_loss:.2f}")

    if profit_loss > 0:
        print("Status: PROFIT")
    elif profit_loss < 0:
        print("Status: LOSS")
    else:
        print("Status: NO PROFIT / NO LOSS")


# Update current stock price
def update_stock(portfolio):
    print("\n--- Update Stock Price ---")

    symbol = input("Enter stock symbol: ").strip().upper()

    for stock in portfolio:
        if stock["symbol"] == symbol:
            try:
                new_price = float(input("Enter new current price (₹): "))

                if new_price <= 0:
                    print("Price must be greater than zero.")
                    return

                stock["current_price"] = new_price
                save_portfolio(portfolio)

                print("Stock price updated successfully!")
                return

            except ValueError:
                print("Please enter a valid price.")
                return

    print("Stock not found.")


# Delete a stock
def delete_stock(portfolio):
    print("\n--- Delete Stock ---")

    symbol = input("Enter stock symbol: ").strip().upper()

    for stock in portfolio:
        if stock["symbol"] == symbol:
            portfolio.remove(stock)
            save_portfolio(portfolio)
            print("Stock deleted successfully!")
            return

    print("Stock not found.")


# Main menu
def main():
    portfolio = load_portfolio()

    while True:
        print("\n================================")
        print("       STOCK PORTFOLIO TRACKER")
        print("================================")
        print("1. Add Stock")
        print("2. View Portfolio")
        print("3. Portfolio Summary")
        print("4. Update Stock Price")
        print("5. Delete Stock")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_stock(portfolio)

        elif choice == "2":
            view_portfolio(portfolio)

        elif choice == "3":
            portfolio_summary(portfolio)

        elif choice == "4":
            update_stock(portfolio)

        elif choice == "5":
            delete_stock(portfolio)

        elif choice == "6":
            save_portfolio(portfolio)
            print("Thank you for using Stock Portfolio Tracker!")
            break

        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
