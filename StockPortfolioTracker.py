print("------------ STOCK PORTFOLIO ------------")

portfolio = {}

while True:
    stock = input("Enter stock name (or 'done' to finish): ").lower()

    if stock == "done":
        break

    shares = int(input("Enter number of shares: "))
    price = float(input("Enter price per share: "))

    total = shares * price

    portfolio[stock] = total

print("\n------------ PORTFOLIO ------------")

grand_total = 0

for stock in portfolio:
    print(stock, "=", portfolio[stock])

    grand_total += portfolio[stock]

print("-------------------------------")
print("Total investment:", grand_total)