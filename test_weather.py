import unittest
from unittest.mock import patch

import weather


class TestDescribeWeatherCode(unittest.TestCase):

    def test_known_code(self):
        self.assertEqual(weather.describe_weather_code(0), "Bezchmurnie")

    def test_another_known_code(self):
        self.assertEqual(weather.describe_weather_code(95), "Burza")

    def test_unknown_code(self):
        self.assertEqual(weather.describe_weather_code(999), "Nieznane warunki")


class TestFormatWeather(unittest.TestCase):

    def test_format_contains_all_fields(self):
        data = {
            "city": "Kraków",
            "temperature": 21.5,
            "wind_speed": 10.0,
            "description": "Bezchmurnie",
        }
        result = weather.format_weather(data)

        self.assertIn("Kraków", result)
        self.assertIn("21.5", result)
        self.assertIn("10.0", result)
        self.assertIn("Bezchmurnie", result)


class TestGetCoordinates(unittest.TestCase):

    @patch("weather.requests.get")
    def test_returns_coordinates(self, mock_get):
        mock_get.return_value.json.return_value = {
            "results": [
                {"latitude": 52.23, "longitude": 21.01, "name": "Warszawa"}
            ]
        }
        mock_get.return_value.raise_for_status.return_value = None

        lat, lon, name = weather.get_coordinates("Warszawa")

        self.assertEqual(lat, 52.23)
        self.assertEqual(lon, 21.01)
        self.assertEqual(name, "Warszawa")

    @patch("weather.requests.get")
    def test_city_not_found_raises(self, mock_get):
        mock_get.return_value.json.return_value = {"results": []}
        mock_get.return_value.raise_for_status.return_value = None

        with self.assertRaises(ValueError):
            weather.get_coordinates("NieistniejąceMiasto")


class TestGetCurrentWeather(unittest.TestCase):

    @patch("weather.requests.get")
    def test_parses_current_weather(self, mock_get):
        mock_get.return_value.json.return_value = {
            "current": {
                "temperature_2m": 18.0,
                "wind_speed_10m": 5.0,
                "weather_code": 3,
            }
        }
        mock_get.return_value.raise_for_status.return_value = None

        result = weather.get_current_weather(52.23, 21.01)

        self.assertEqual(result["temperature"], 18.0)
        self.assertEqual(result["wind_speed"], 5.0)
        self.assertEqual(result["description"], "Zachmurzenie")


if __name__ == "__main__":
    unittest.main()
