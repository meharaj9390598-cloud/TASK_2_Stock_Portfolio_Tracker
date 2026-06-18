stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

stock = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

if stock in stocks:
    total = stocks[stock] * quantity
    print("Total Investment Value =", total)
else:
    print("Stock not found")
