# Hardcoded stock prices
stock_prices = {
    "RAMS": 280,
    "MARS": 250,
    "GOODS": 300,
    "ABCD": 450,
    "SUDO": 350
}

total_investment = 0
portfolio_details = []

print("=== Stock Portfolio Tracker ===")

while True:
    stock_name = input("Enter stock symbol (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        detail = (
            f"{stock_name}: {quantity} shares × "
            f"${stock_prices[stock_name]} = ${investment}"
        )

        portfolio_details.append(detail)

    else:
        print("Stock not found in price list.")

print("\n--- Portfolio Summary ---")

for item in portfolio_details:
    print(item)

print("\nTotal Investment Value = $", total_investment)

# Optional: Save result to a text file
file = open("portfolio.txt", "w")

file.write("Portfolio Summary\n")
file.write("-----------------\n")

for item in portfolio_details:
    file.write(item + "\n")

file.write(f"\nTotal Investment Value = ${total_investment}")

file.close()

print("\nPortfolio saved to portfolio.txt")