import csv
# import os
from datetime import datetime

STOCK_PRICES = {
    "AAPL":  182.50,
    "TSLA":  251.00,
    "GOOGL": 175.30,
    "MSFT":  415.80,
    "AMZN":  189.60,
    "NVDA":  875.40,
    "META":  502.30,
    "NFLX":  645.90,
    "AMD":   165.20,
    "INTC":   35.10,
}

def display_available_stocks():
    print("\n" + "=" * 45)
    print(f"  {'TICKER':<10} {'PRICE (USD)':>15}")
    print("=" * 45)
    for ticker, price in STOCK_PRICES.items():
        print(f"  {ticker:<10} ${price:>14.2f}")
    print("=" * 45)

def get_portfolio_from_user():
    """Prompt the user to enter stocks and quantities."""
    portfolio = {}

    print("\n  Enter stock ticker and quantity (e.g. AAPL 10).")
    print("  Type 'done' when finished, 'list' to see prices.\n")

    while True:
        raw = input("  >> ").strip().upper()

        if raw == "DONE":
            break
        if raw == "LIST":
            display_available_stocks()
            continue
        if raw == "":
            continue

        parts = raw.split()
        if len(parts) != 2:
            print("  ⚠  Please enter exactly two values: TICKER QUANTITY")
            continue

        ticker, qty_str = parts
        if ticker not in STOCK_PRICES:
            print(f"  ⚠  '{ticker}' not found. Type 'list' to see available stocks.")
            continue

        try:
            qty = float(qty_str)
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("  ⚠  Quantity must be a positive number.")
            continue

        if ticker in portfolio:
            portfolio[ticker] += qty
            print(f"  ✔  Updated {ticker}: total {portfolio[ticker]:.2f} shares.")
        else:
            portfolio[ticker] = qty
            print(f"  ✔  Added {ticker}: {qty:.2f} shares.")

    return portfolio

def calculate_portfolio(portfolio):
    """Return a list of rows: (ticker, qty, price, value)."""
    rows = []
    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        value = qty * price
        rows.append((ticker, qty, price, value))
    return rows

def display_summary(rows):
    """Pretty-print the portfolio summary table."""
    total = sum(r[3] for r in rows)

    print("\n" + "=" * 60)
    print("  PORTFOLIO SUMMARY")
    print("=" * 60)
    print(f"  {'STOCK':<8} {'QTY':>8} {'PRICE (USD)':>14} {'VALUE (USD)':>14}")
    print("-" * 60)
    for ticker, qty, price, value in rows:
        print(f"  {ticker:<8} {qty:>8.2f} ${price:>13.2f} ${value:>13.2f}")
    print("=" * 60)
    print(f"  {'TOTAL INVESTMENT':>43}  ${total:>12.2f}")
    print("=" * 60)
    return total

def save_results(rows, total):
    """Ask the user whether to save results, then save as .txt or .csv."""
    print("\n  Save results?")
    print("  [1] Save as .txt")
    print("  [2] Save as .csv")
    print("  [3] Skip")

    choice = input("  >> ").strip()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if choice == "1":
        filename = f"portfolio_{timestamp}.txt"
        with open(filename, "w") as f:
            f.write("STOCK PORTFOLIO TRACKER\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n")
            f.write(f"{'STOCK':<8} {'QTY':>8} {'PRICE':>14} {'VALUE':>14}\n")
            f.write("-" * 60 + "\n")
            for ticker, qty, price, value in rows:
                f.write(f"{ticker:<8} {qty:>8.2f} ${price:>13.2f} ${value:>13.2f}\n")
            f.write("=" * 60 + "\n")
            f.write(f"{'TOTAL INVESTMENT':>44} ${total:>12.2f}\n")
        print(f"\n  ✔  Saved to '{filename}'")

    elif choice == "2":
        filename = f"portfolio_{timestamp}.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price (USD)", "Value (USD)"])
            for ticker, qty, price, value in rows:
                writer.writerow([ticker, round(qty, 2), round(price, 2), round(value, 2)])
            writer.writerow([])
            writer.writerow(["Total Investment", "", "", round(total, 2)])
        print(f"\n  ✔  Saved to '{filename}'")

    else:
        print("\n  Results not saved.")

def main():
    print("\n" + "=" * 60)
    print("         📈  STOCK PORTFOLIO TRACKER")
    print("=" * 60)

    display_available_stocks()
    portfolio = get_portfolio_from_user()

    if not portfolio:
        print("\n  No stocks entered. Exiting.")
        return

    rows = calculate_portfolio(portfolio)
    total = display_summary(rows)
    save_results(rows, total)

    print("\n  Thank you for using the Portfolio Tracker!\n")


if __name__ == "__main__":
    main()
