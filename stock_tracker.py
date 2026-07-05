"""
Stock Portfolio Tracker (Simplified)
CodeAlpha Python Programming Internship

Calculates total investment value based on user-entered stock names and
quantities, using a hardcoded dictionary of stock prices. Optionally saves
the result to a .txt file.

Key Concepts Used: dictionary, input/output, basic arithmetic, file handling.
"""

# Hardcoded stock prices (price per share)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 145,
    "MSFT": 410,
    "INFY": 1500,
    "TCS": 3800,
}


def show_available_stocks():
    """Print the list of stocks available to invest in."""
    print("\nAvailable stocks and their prices:")
    for stock, price in STOCK_PRICES.items():
        print(f"  {stock}: {price}")


def get_user_investments():
    """
    Repeatedly ask the user for stock name and quantity.
    Returns a dictionary of {stock: quantity} entered by the user.
    """
    investments = {}

    while True:
        stock = input("\nEnter stock name (or 'done' to finish): ").upper().strip()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print(f"'{stock}' is not in the available stock list. Please try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
            if quantity <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Please enter a valid whole number for quantity.")
            continue

        # If the stock was already entered, add to the existing quantity
        investments[stock] = investments.get(stock, 0) + quantity
        print(f"Added {quantity} share(s) of {stock}.")

    return investments


def calculate_total_investment(investments):
    """
    Given a dictionary of {stock: quantity}, calculate the investment
    value for each stock and the overall total.
    Returns (breakdown_dict, total_value).
    """
    breakdown = {}
    total_value = 0

    for stock, quantity in investments.items():
        price = STOCK_PRICES[stock]
        value = price * quantity
        breakdown[stock] = value
        total_value += value

    return breakdown, total_value


def display_summary(investments, breakdown, total_value):
    """Print a formatted summary of the investment."""
    print("\n" + "=" * 45)
    print(f"{'Stock':<10}{'Qty':<8}{'Price':<10}{'Value':<12}")
    print("=" * 45)

    for stock, quantity in investments.items():
        price = STOCK_PRICES[stock]
        value = breakdown[stock]
        print(f"{stock:<10}{quantity:<8}{price:<10}{value:<12}")

    print("=" * 45)
    print(f"Total Investment Value: {total_value}")
    print("=" * 45)


def save_to_file(investments, breakdown, total_value):
    """Save the investment summary to a .txt file."""
    filename = "investment_summary.txt"

    with open(filename, "w") as f:
        f.write("Stock Portfolio Investment Summary\n")
        f.write("=" * 45 + "\n")
        f.write(f"{'Stock':<10}{'Qty':<8}{'Price':<10}{'Value':<12}\n")
        f.write("=" * 45 + "\n")

        for stock, quantity in investments.items():
            price = STOCK_PRICES[stock]
            value = breakdown[stock]
            f.write(f"{stock:<10}{quantity:<8}{price:<10}{value:<12}\n")

        f.write("=" * 45 + "\n")
        f.write(f"Total Investment Value: {total_value}\n")

    print(f"\nSummary saved to '{filename}'")


def main():
    print("=" * 45)
    print(" Stock Portfolio Tracker")
    print("=" * 45)

    show_available_stocks()
    investments = get_user_investments()

    if not investments:
        print("\nNo stocks were entered. Exiting.")
        return

    breakdown, total_value = calculate_total_investment(investments)
    display_summary(investments, breakdown, total_value)

    choice = input("\nSave this summary to a file? (y/n): ").strip().lower()
    if choice == "y":
        save_to_file(investments, breakdown, total_value)
    else:
        print("Summary not saved.")


if __name__ == "__main__":
    main()
