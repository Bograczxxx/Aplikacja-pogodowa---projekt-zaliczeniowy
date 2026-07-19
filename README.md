# Aplikacja Pogodowa 🌤️

Prosty program konsolowy w Pythonie, który pobiera i wyświetla **aktualną pogodę**
dla dowolnego miasta. Dane pochodzą z darmowego, publicznego API
[Open-Meteo](https://open-meteo.com/) (nie wymaga klucza API).

## Funkcje

- Wyszukiwanie miasta po nazwie (geocoding).
- Pobieranie bieżącej temperatury, prędkości wiatru i warunków pogodowych.
- Czytelny opis pogody po polsku (na podstawie kodów WMO).

## Użyte API

W projekcie wykorzystano zewnętrzne **API Open-Meteo**:

- **Geocoding API** — zamiana nazwy miasta na współrzędne geograficzne.
- **Forecast API** — pobranie aktualnych warunków pogodowych dla współrzędnych.

## Struktura projektu

```
.
├── app.py             # Program uruchamiany z konsoli (wejście użytkownika)
├── weather.py         # Logika: pobieranie danych z API i formatowanie
├── test_weather.py    # Testy jednostkowe (unittest)
├── requirements.txt   # Zależności (requests)
├── .gitignore
└── README.md
```

- **`weather.py`** — zawiera całą logikę podzieloną na małe funkcje:
  `get_coordinates`, `get_current_weather`, `get_weather_for_city`,
  `describe_weather_code`, `format_weather`.
- **`app.py`** — obsługuje interakcję z użytkownikiem i uruchamia program.
- **`test_weather.py`** — testy jednostkowe sprawdzające logikę (bez połączenia z siecią —
  odpowiedzi API są mockowane).

## Instalacja

```bash
pip install -r requirements.txt
```

## Uruchomienie

```bash
# Program zapyta o miasto:
python app.py

# Lub podaj miasto jako argument:
python app.py Warszawa
```

Przykładowy wynik:

```
Pogoda dla: Warszawa
  Temperatura: 21.5°C
  Wiatr:       10.0 km/h
  Warunki:     Bezchmurnie
```

## Testy jednostkowe

Testy napisane w bibliotece `unittest` (część standardowej biblioteki Pythona).
Sprawdzają m.in. tłumaczenie kodów pogodowych, formatowanie wyniku oraz
parsowanie odpowiedzi API (z użyciem mocków, więc działają offline).

```bash
python -m unittest -v
```

## Wymagania

- Python 3.8+
- Biblioteka `requests`
