# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0
report = []

# Number of different stocks
num_stocks = int(input("Enter the number of different stocks: "))

for i in range(num_stocks):
    print(f"\nStock {i + 1}")

    stock_name = input("Enter stock name (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment

        report.append(f"{stock_name} - Quantity: {quantity}, Price: ${price}, Total: ${investment}")
    else:
        print("Invalid stock name!")

print("\n========== Portfolio Summary ==========")

for item in report:
    print(item)

print("---------------------------------------")
print(f"Total Investment Value = ${total_investment}")

# Save report to file
with open("portfolio_report.txt", "w") as file:
    file.write("Stock Portfolio Report\n")
    file.write("=========================\n")

    for item in report:
        file.write(item + "\n")

    file.write("\n")
    file.write(f"Total Investment Value = ${total_investment}")

print("\nReport saved successfully as portfolio_report.txt")