import unittest
from unittest.mock import patch

import requests

from weather import format_singapore_weather, get_singapore_weather


class SingaporeWeatherTests(unittest.TestCase):
    @patch("weather.get_pm25_weather", return_value={"items": []})
    @patch("weather.get_psi_weather", return_value={"items": []})
    @patch("weather.get_24hour_weather", return_value={"records": []})
    @patch("weather.get_2hour_weather", side_effect=requests.Timeout)
    def test_unavailable_nea_data_does_not_prevent_report(
        self, _two_hour, _twenty_four_hour, _psi, _pm25
    ):
        weather = get_singapore_weather()

        report = format_singapore_weather(weather)

        self.assertTrue(weather["data_unavailable"])
        self.assertIn(
            "NEA APIs are having some issues; some weather data may be unavailable.",
            report,
        )
        self.assertIn("Singapore Weather", report)


if __name__ == "__main__":
    unittest.main()
