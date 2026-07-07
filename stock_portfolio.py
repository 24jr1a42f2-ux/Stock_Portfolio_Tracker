# CodeAlpha Internship
# Task 2 - Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 135
}

total_investment = 0
portfolio = {}

print("=" * 45)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 45)

while True:
    stock = input("\nEnter Stock Symbol (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available.")
        continue

    try:
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\n------ PORTFOLIO SUMMARY ------")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value
    print(f"{stock} : {quantity} shares × ${stock_prices[stock]} = ${value}")

print("-" * 35)
print(f"Total Investment Value = ${total_investment}")

# Save to file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("-" * 35 + "\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${value}\n")

    file.write("-" * 35 + "\n")
    file.write(f"Total Investment = ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")