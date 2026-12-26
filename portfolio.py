"""Calculate the value of a portfolio using fixed demonstration prices."""

import csv
from pathlib import Path

# Fictional, fixed USD prices for the internship exercise; not live quotes.
PRICES = {"AAPL": 180, "TSLA": 250, "MSFT": 420, "GOOGL": 175, "AMZN": 185}


def add_holding(holdings, symbol, quantity):
    """Validate an entry and accumulate shares of the same stock."""
    symbol = symbol.strip().upper()
    if symbol not in PRICES:
        raise ValueError("Unknown stock symbol.")
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        raise ValueError("Quantity must be a positive whole number.")
    holdings[symbol] = holdings.get(symbol, 0) + quantity


def portfolio_rows(holdings):
    """Return symbol, quantity, fixed unit price and value for each holding."""
    return [(symbol, quantity, PRICES[symbol], quantity * PRICES[symbol])
            for symbol, quantity in sorted(holdings.items())]


def total_value(holdings):
    return sum(row[3] for row in portfolio_rows(holdings))


def save_csv(holdings, filename):
    """Write an itemized CSV report, including the total."""
    filename = Path(filename)
    with filename.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price (USD)", "Value (USD)"])
        writer.writerows(portfolio_rows(holdings))
        writer.writerow(["TOTAL", "", "", total_value(holdings)])
    return filename


def main():
    holdings = {}
    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Fixed illustrative USD prices only; not current market quotes.\n")
    for symbol, price in PRICES.items():
        print(f"{symbol:6} ${price:,.2f}")
    print("\nEnter stock symbols and quantities, or DONE to finish.")

    while True:
        symbol = input("\nStock symbol: ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in PRICES:
            print("Unknown stock. Choose from the displayed symbols.")
            continue
        try:
            quantity = int(input("Number of shares: "))
            add_holding(holdings, symbol, quantity)
            print(f"Added {quantity} share(s) of {symbol}.")
        except ValueError:
            print("Enter a positive whole-number quantity.")

    if not holdings:
        print("No holdings entered.")
        return

    print("\nPORTFOLIO SUMMARY")
    print(f"{'Stock':<8}{'Shares':>10}{'Price (USD)':>16}{'Value (USD)':>18}")
    print("-" * 52)
    for symbol, quantity, price, value in portfolio_rows(holdings):
        print(f"{symbol:<8}{quantity:>10}{price:>16,.2f}{value:>18,.2f}")
    print("-" * 52)
    print(f"Total fixed-price portfolio value: USD {total_value(holdings):,.2f}")

    if input("Save report as CSV? (y/n): ").strip().lower() in {"y", "yes"}:
        path = Path("portfolio_report.csv")
        if path.exists():
            if input("Report already exists. Overwrite it? (y/n): ").strip().lower() not in {"y", "yes"}:
                print("Existing report kept unchanged.")
                return
        try:
            save_csv(holdings, path)
            print(f"Report saved: {path.resolve()}")
        except OSError as error:
            print(f"Could not save report: {error}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nTracker closed.")
