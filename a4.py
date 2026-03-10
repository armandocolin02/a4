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

