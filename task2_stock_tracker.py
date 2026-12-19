"""Task 2: Stock Portfolio Tracker (CodeAlpha)"""

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 125,
}


def main():
    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks and prices:")
    for name, price in STOCK_PRICES.items():
        print(f"  {name}: ${price}")
    print("\nEnter stock name and quantity. Type 'done' as the stock name to finish.\n")

    portfolio = {}
    while True:
        name = input("Stock name: ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("Stock not found. Choose from the list above.\n")
            continue
        try:
            qty = int(input("Quantity: "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("Please enter a positive whole number.\n")
            continue
        portfolio[name] = portfolio.get(name, 0) + qty
        print(f"Added {qty} x {name}\n")

    if not portfolio:
        print("No stocks entered.")
        return

    total = 0
    lines = ["Stock Portfolio Summary", "-" * 40]
    for name, qty in portfolio.items():
        value = STOCK_PRICES[name] * qty
        total += value
        lines.append(f"{name:<8} {qty:>5} x ${STOCK_PRICES[name]:<6} = ${value}")
    lines.append("-" * 40)
    lines.append(f"Total investment value: ${total}")

    print("\n" + "\n".join(lines))

    save = input("\nSave result to file? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio.txt", "w") as f:
            f.write("\n".join(lines) + "\n")
        print("Saved to portfolio.txt")


if __name__ == "__main__":
    main()
