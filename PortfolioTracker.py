import csv

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130
}

portfolio = {}
total_investment = 0

# User input
n = int(input("Enter number of different stocks: "))

for i in range(n):
    stock = input("Enter stock name (e.g., AAPL): ").upper()
    quantity = int(input(f"Enter quantity of {stock}: "))
    
    if stock in stock_prices:
        portfolio[stock] = quantity
    else:
        print(f"{stock} not found in price list. Skipping...")

print("\n--- Portfolio Summary ---")

# Calculation + Display
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    total_investment += value
    
    print(f"{stock}: {quantity} shares × ${price} = ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

# Save to TXT file
with open("portfolio.txt", "w") as file:
    file.write("--- Portfolio Summary ---\n")
    
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        file.write(f"{stock}: {quantity} × ${price} = ${value}\n")
    
    file.write(f"\nTotal Investment Value: ${total_investment}")

# Save to CSV file
with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)
    
    writer.writerow(["Stock", "Quantity", "Price", "Total Value"])
    
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        writer.writerow([stock, quantity, price, value])
    
    writer.writerow(["", "", "Total", total_investment])

print("\nFiles saved: portfolio.txt and portfolio.csv")