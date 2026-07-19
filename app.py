import sys

import requests

from weather import get_weather_for_city, format_weather


def main():
    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
    else:
        city = input("Podaj miasto: ").strip()

    if not city:
        print("Nie podano miasta.")
        return

    try:
        weather = get_weather_for_city(city)
        print(format_weather(weather))
    except ValueError as error:
        print(error)
    except requests.RequestException:
        print("Błąd połączenia z API pogodowym. Spróbuj ponownie.")


if __name__ == "__main__":
    main()
