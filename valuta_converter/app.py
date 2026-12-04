
import requests
import sys

BASE_URL = "https://api.frankfurter.dev/v2/rate"

def valuta_converter(from_currency, to_currency, amount):
    url = f"{BASE_URL}/{from_currency}/{to_currency}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        rate = data["rate"]

        result = amount * rate
        return result

    except requests.exceptions.RequestException:
        print("məlumatlar əldə edilə bilmədi")
        return None

    except (KeyError, ValueError):
        return None


if len(sys.argv) != 4:
    sys.exit(1)

try:
    from_currency = sys.argv[1].upper()
    to_currency = sys.argv[2].upper()
    amount = float(sys.argv[3])

    if amount < 0:
        print("mebləğ mənfi ola bilməz.")
        sys.exit(1)

except ValueError:
    print("mebleg rəqəm olmalıdır.")
    sys.exit(1)


result = valuta_converter(from_currency, to_currency, amount)

if result is not None:
    print(f"{amount:.2f} {from_currency} = {result:.2f} {to_currency}")

    conversion_azn = valuta_converter(from_currency, "AZN", amount)
    if conversion_azn is not None:
        print(f"{amount:.2f} {from_currency} = {conversion_azn:.2f} AZN")
