import requests as r

cache = {}

base_currency = input("Enter your currency: > ").lower()
response = r.get(f"http://www.floatrates.com/daily/{base_currency}.json").json()

if base_currency != 'usd':
    cache['usd'] = response['usd']['rate']
if base_currency != 'eur':
    cache['eur'] = response['eur']['rate']

while True:
    target_currency = input("Enter the currency you want to convert to: > ").lower()
    if not target_currency:
        break

    amount = float(input("> "))

    print("Checking the cache...")

    if target_currency in cache:
        print("It is in the cache!")
        rate = cache[target_currency]
    else:
        print("Sorry, but it is not in the cache!")

        rate = response[target_currency]['rate']
        cache[target_currency] = rate

    result = round(amount * rate, 2)
    print(f"You received {result} {target_currency.upper()}.")