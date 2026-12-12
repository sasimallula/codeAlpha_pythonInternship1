
# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 190,
    "MSFT": 420
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

n = int(input("Enter number of stocks: "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        print("Stock:", stock_name)
        print("Price:", price)
        print("Investment:", investment)

    else:
        print("Stock not available!")

print("\nTotal Investment:", total_investment)

# Saving result in a text file

with open("portfolio.txt", "w") as file:
    file.write("Total Investment: " + str(total_investment))

print("Result saved successfully!")
