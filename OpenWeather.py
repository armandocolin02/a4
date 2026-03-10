# openweather.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Candido Armando Colin Mejia
# ccolinme@uci.edu
# 56964382

from WebAPI import WebAPI

class OpenWeather(WebAPI):
    def __init__(self, zipcode = "92697", ccode = "US"):
        super().__init__()
        self.zipcode = zipcode
        self.ccode = ccode
        self.temperature = None
        self.high_temperature = None
        self.low_temperature = None
        self.longitude = None
        self.latitude = None
        self.description = None
        self.humidity = None
        self.city = None

