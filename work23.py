rates = {"USD": 40.2, "EUR": 42.5, "PLN": 9.6}
print("USD = 40.2")
print("EUR = 42.5")
print("PLN = 9.6")
currency = input("Валюта: ")
money = float(input("гривень: "))
if currency in rates:
    result = money / rates[currency]
    print(result)
else:
    print("немає такої валюти")
