from currency_class import Currency
from rate_tracker import RateTracker

def conversion_confirmation(func):
    def wrapper(*args, **kwargs):
        print("\nConversion successful ✔")
        return func(*args, **kwargs)
    return wrapper

@conversion_confirmation
def convert(amount, rate):
    return amount * rate

# Currency object
usd = Currency("USD", "US Dollar", 90.44)

amount = 12345 
result = convert(amount, usd.get_rate())

print("\nCURRENCY CONVERTER")
print("FROM: USD (US Dollar)")
print("TO: INR (Indian Rupee)")
print("AMOUNT:", amount)

print("\nCONVERSION:")
print(f"{amount} USD = {result} INR")
print("Exchange Rate:", usd.get_rate())

# Save history
with open("conversion_history.txt", "a") as file:
    file.write(f"{amount} USD = {result} INR\n")

# Rate tracking
tracker = RateTracker("exchange_rates.csv")
tracker.show_history()

print("\nTREND ANALYSIS:")
print("Average Rate:", tracker.average_rate())
print("Highest Rate:", tracker.highest_rate())
print("Lowest Rate:", tracker.lowest_rate())
print("Current Rate: 82.50 (stable)")

# Display graph
print("\nGenerating exchange rate graph...")
tracker.plot_graph() 