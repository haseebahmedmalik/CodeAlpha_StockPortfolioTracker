stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 170,
    "AMZN": 190
}

portfolio = {}
total_value = 0

print("=" * 50)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 50)

while True:
    stock = input("Enter Stock Symbol (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock symbol! Please try again.")
        continue

    quantity = int(input("Enter Quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than 0.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\n" + "=" * 50)
print("           PORTFOLIO SUMMARY")
print("=" * 50)

with open("portfolio_summary.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=" * 40 + "\n")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        total_value += value

        print(f"\nStock    : {stock}")
        print(f"Price    : ${price}")
        print(f"Quantity : {quantity}")
        print(f"Value    : ${value}")

        file.write(f"Stock    : {stock}\n")
        file.write(f"Price    : ${price}\n")
        file.write(f"Quantity : {quantity}\n")
        file.write(f"Value    : ${value}\n")
        file.write("-" * 40 + "\n")

    print("\n" + "=" * 50)
    print(f"Total Investment Value: ${total_value}")
    print("=" * 50)

    file.write("\n")
    file.write("=" * 40 + "\n")
    file.write(f"Total Investment Value: ${total_value}\n")
    file.write("=" * 40 + "\n")

print("\nPortfolio summary has been saved to 'portfolio_summary.txt'.")