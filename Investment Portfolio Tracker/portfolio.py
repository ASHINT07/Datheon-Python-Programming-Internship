
import csv
import yfinance as yf

# Store portfolio details
portfolio = {}

print("=" * 50)
print("       INVESTMENT PORTFOLIO TRACKER")
print("=" * 50)

# Get number of stocks
while True:
    try:
        number_of_stocks = int(input("Enter the number of stocks: "))

        if number_of_stocks > 0:
            break
        else:
            print("Please enter a number greater than zero.")

    except ValueError:
        print("Please enter a valid whole number.")


# Collect stock information
for i in range(number_of_stocks):

    print(f"\nStock {i + 1}")

    # Get ticker symbol
    while True:
        ticker = input("Enter stock ticker symbol: ").strip().upper()

        if not ticker:
            print("Ticker cannot be empty.")
        elif ticker in portfolio:
            print("This stock has already been entered.")
        else:
            break

    # Get purchase price
    while True:
        try:
            buy_price = float(input("Enter purchase price per share: "))

            if buy_price > 0:
                break
            else:
                print("Price must be greater than zero.")

        except ValueError:
            print("Enter a valid price.")

    # Get quantity
    while True:
        try:
            quantity = int(input("Enter number of shares: "))

            if quantity > 0:
                break
            else:
                print("Quantity must be greater than zero.")

        except ValueError:
            print("Enter a valid whole number.")

    # Fetch latest available stock price
    print("\nFetching stock price from Yahoo Finance...")

    try:
        stock = yf.Ticker(ticker)
        history = stock.history(period="5d")

        closing_prices = history["Close"].dropna()

        if closing_prices.empty:
            raise ValueError("No stock price data available.")

        current_price = float(closing_prices.iloc[-1])

        print(f"Latest available closing price: {current_price:.2f}")

    except Exception as error:
        print("Unable to fetch stock price automatically.")
        print("Reason:", error)

        while True:
            try:
                current_price = float(
                    input("Enter current price manually: ")
                )

                if current_price > 0:
                    break
                else:
                    print("Price must be greater than zero.")

            except ValueError:
                print("Enter a valid price.")

    # Store stock information
    portfolio[ticker] = {
        "buy_price": buy_price,
        "quantity": quantity,
        "current_price": current_price
    }



# Calculate portfolio performance
total_invested = 0
total_current_value = 0

print("\n" + "=" * 50)
print("              PORTFOLIO SUMMARY")
print("=" * 50)

# Open CSV file
with open("portfolio_summary.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Ticker",
        "Buy Price",
        "Quantity",
        "Current Price",
        "Invested Amount",
        "Current Value",
        "Profit/Loss",
        "Gain/Loss (%)"
    ])

    # Process each stock
    for ticker, details in portfolio.items():

        buy_price = details["buy_price"]
        quantity = details["quantity"]
        current_price = details["current_price"]

        # Calculate values
        invested = buy_price * quantity
        current_value = current_price * quantity
        profit_loss = current_value - invested
        percentage = (profit_loss / invested) * 100

        total_invested += invested
        total_current_value += current_value

        # Display stock information
        print(f"\nStock: {ticker}")
        print(f"Purchase Price: {buy_price:.2f}")
        print(f"Quantity: {quantity}")
        print(f"Current Price: {current_price:.2f}")
        print(f"Invested Amount: {invested:.2f}")
        print(f"Current Value: {current_value:.2f}")
        print(f"Profit/Loss: {profit_loss:.2f}")
        print(f"Gain/Loss: {percentage:.2f}%")

        # Save to CSV
        writer.writerow([
            ticker,
            round(buy_price, 2),
            quantity,
            round(current_price, 2),
            round(invested, 2),
            round(current_value, 2),
            round(profit_loss, 2),
            round(percentage, 2)
        ])

# Calculate total portfolio performance
total_profit_loss = total_current_value - total_invested
total_percentage = (total_profit_loss / total_invested) * 100

print("\n" + "=" * 50)
print("              TOTAL PORTFOLIO")
print("=" * 50)

print(f"Total Invested: {total_invested:.2f}")
print(f"Total Current Value: {total_current_value:.2f}")
print(f"Total Profit/Loss: {total_profit_loss:.2f}")
print(f"Overall Gain/Loss: {total_percentage:.2f}%")

print("\nPortfolio report saved to portfolio_summary.csv")
print("=" * 50)
