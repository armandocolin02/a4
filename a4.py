# a4.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Candido Armando Colin Mejia
# ccolinme@uci.edu
# 56964382

from WebAPI import WebAPI
from OpenWeather import OpenWeather
from LastFM import LastFM

def test_api(message: str, apikey: str, webapi_instance: WebAPI) -> None:
    webapi_instance.set_apikey(apikey)

    try:
        webapi_instance.load_data()
        result = webapi_instance.transclude(message)
        print(result)
    except Exception as e:
        print(f" error {e}")


def main() -> None:
    OPENWEATHER_API_KEY = "6cf3e6f281e97599038af69ab5164d8e"
    LASTFM_API_KEY = "8d1bdea4676f5f0256757bea218ecba9"
    open_weather_obj = OpenWeather()
    lastfm_obj = LastFM()

    print("--- Testing OpenWeather API ---")

    weather_test_message = "testing the weather: it is currrently @weather outside."
    test_api(weather_test_message, OPENWEATHER_API_KEY, open_weather_obj)
    print("\n--- Testing Last.Fm API ---")
    lastfm_test_message = "testing lastfm: the user recenly listened to @lastfm."
    test_api(lastfm_test_message, LASTFM_API_KEY, lastfm_obj)

if __name__ == '__main__':
    main()

