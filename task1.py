import csv
import difflib

# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 300,
    "GOOG": 2700,
    "TATA": 175,
    "SBI BANK": 892
}

# Dictionary to store user's portfolio
portfolio = {}

print(" Welcome to Stock Portfolio Tracker ")
print("Available stocks and prices:", stock_prices)

# --- Step 1: Get user input ---
while True:
    stock = input("\nEnter stock symbol (or type 'done' to finish): ").upper()
    
    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available in price list!")

        # Suggest closest matches
        suggestions = difflib.get_close_matches(stock, stock_prices.keys(), n=2, cutoff=0.5)
        if suggestions:
            print(f" Did you mean: {', '.join(suggestions)} ?")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
        if quantity <= 0:
            print(" Quantity must be greater than 0.")
            continue
    except ValueError:
        print(" Invalid input! Please enter a number.")
        continue

    # Add stock to portfolio
    portfolio[stock] = portfolio.get(stock, 0) + quantity

# --- Step 2: Calculate total investment ---
total_value = 0
print("\n💼 Your Portfolio Summary:")
print("-" * 40)

for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock} - Quantity: {qty}, Price: {price}, Value: {value}")

print("-" * 40)
print(f"✅ Total Investment Value: ${total_value}")

# --- Step 3: Save results to file ---
if portfolio:
    save_choice = input("\nDo you want to save results to file? (y/n): ").lower()
    if save_choice == "y":
        file_type = input("Save as 'txt' or 'csv'?: ").lower()

        if file_type == "txt":
            with open("portfolio.txt", "w") as f:
                f.write("Stock Portfolio Summary\n")
                f.write("-" * 30 + "\n")
                for stock, qty in portfolio.items():
                    price = stock_prices[stock]
                    value = price * qty
                    f.write(f"{stock} - Quantity: {qty}, Price: {price}, Value: {value}\n")
                f.write("-" * 30 + "\n")
                f.write(f"Total Investment Value: ${total_value}\n")
            print("📄 Portfolio saved to 'portfolio.txt'")

        elif file_type == "csv":
            with open("portfolio.csv", "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Stock", "Quantity", "Price", "Value"])
                for stock, qty in portfolio.items():
                    writer.writerow([stock, qty, stock_prices[stock], stock_prices[stock] * qty])
                writer.writerow(["Total", "", "", total_value])
            print("📊 Portfolio saved to 'portfolio.csv'")

        else:
            print("❌ Invalid choice. File not saved.")
else:
    print("⚠ No stocks entered. Nothing to save.")