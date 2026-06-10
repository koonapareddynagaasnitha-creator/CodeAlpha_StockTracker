print("📊 Stock Portfolio Tracker")

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total = 0

while True:
    stock = input("Stock name (or type done): ").upper()

    if stock == "DONE":
        break

    if stock not in stocks:
        print("❌ Stock not found")
        continue

    qty = int(input("Quantity: "))

    cost = stocks[stock] * qty
    total += cost

    print("✔ Value:", cost)

print("\n💰 Total Investment:", total)