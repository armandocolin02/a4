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

    def load_data(self) -> None:
        url = f"http://api.openweathermap.org/data/2.5/weather?zip={self.zipcode},{self.ccode}&units=imperial&appid={self.apikey}"
        weather_data_dict = self._download_url(url)
        main_info = weather_data_dict.get('main', {})
        self.temperature = main_info.get('temp')
        self.high_temperature = main_info.get('temp_max')
        self.low_temperature = main_info.get('temp_min')
        self.humidity = main_info.get('humidity')

        coord_info = weather_data_dict.get('coord', {})
        self.longitude = coord_info.get('lon')
        self.latitude = coord_info.get('lat')

        weather_list = weather_data_dict.get('weather', [])

        if len(weather_list) > 0:
            first_weather_item = weather_list[0]
            self.description = first_weather_item.get('description')
        self.city = weather_data_dict.get('name')
    

    def transclude(self, message: str) -> str:
        if "@weather" in message and self.description is not None:
            updated_message = message.replace("@weather", str(self.description))
            return updated_message

        return message

