rates = {
    "EUR": 0.85,    # 1 USD = 0.85 EUR
    "INR": 83.0,    # 1 USD = 83.0 INR
    "JPY": 149.5    # 1 USD = 0149.5 JPY
}

amount = float(input("Enter amount in USD: "))
currency = input("Enter Target currency (EUR/INR/JPY): ").upper()

if currency in rates:
    convert = amount * rates[currency]
    print(f"{amount} USD = {convert:.2f} {currency}")
else:
    print("Currency not supported.")