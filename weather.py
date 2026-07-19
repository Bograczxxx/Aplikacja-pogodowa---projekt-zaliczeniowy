import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Bezchmurnie",
    1: "Przeważnie bezchmurnie",
    2: "Częściowe zachmurzenie",
    3: "Zachmurzenie",
    45: "Mgła",
    48: "Marznąca mgła",
    51: "Mżawka",
    61: "Słaby deszcz",
    63: "Umiarkowany deszcz",
    65: "Silny deszcz",
    71: "Słaby śnieg",
    73: "Umiarkowany śnieg",
    75: "Silny śnieg",
    80: "Przelotny deszcz",
    95: "Burza",
}


def describe_weather_code(code):
    return WEATHER_CODES.get(code, "Nieznane warunki")


def get_coordinates(city):
    response = requests.get(
        GEOCODING_URL,
        params={"name": city, "count": 1, "language": "pl"},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    results = data.get("results")
    if not results:
        raise ValueError(f"Nie znaleziono miasta: {city}")

    top = results[0]
    return top["latitude"], top["longitude"], top["name"]


def get_current_weather(latitude, longitude):
    response = requests.get(
        FORECAST_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m,weather_code",
        },
        timeout=10,
    )
    response.raise_for_status()
    current = response.json()["current"]

    return {
        "temperature": current["temperature_2m"],
        "wind_speed": current["wind_speed_10m"],
        "description": describe_weather_code(current["weather_code"]),
    }


def get_weather_for_city(city):
    latitude, longitude, name = get_coordinates(city)
    weather = get_current_weather(latitude, longitude)
    weather["city"] = name
    return weather


def format_weather(weather):
    return (
        f"Pogoda dla: {weather['city']}\n"
        f"  Temperatura: {weather['temperature']}°C\n"
        f"  Wiatr:       {weather['wind_speed']} km/h\n"
        f"  Warunki:     {weather['description']}"
    )
