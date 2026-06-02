# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0
portfolio = []

print("=" * 40)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 40)

while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock symbol. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock] * quantity
        total_investment += investment

        portfolio.append(
            f"{stock} | Price: ${stock_prices[stock]} | Quantity: {quantity} | Value: ${investment}"
        )

        print(f"Added: {stock} x {quantity} = ${investment}")

    except ValueError:
        print("Please enter a valid number.")

print("\n" + "=" * 40)
print("PORTFOLIO SUMMARY")
print("=" * 40)

for item in portfolio:
    print(item)

print(f"\nTotal Investment Value: ${total_investment}")

# Save results to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=" * 40 + "\n")

    for item in portfolio:
        file.write(item + "\n")

    file.write("\n")
    file.write(f"Total Investment Value: ${total_investment}")

print("\nPortfolio saved successfully in 'portfolio.txt'")