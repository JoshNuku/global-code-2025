from pyowm import OWM
from dotenv import load_dotenv
import os
location = input("Where are you located?: ")
load_dotenv()
API_KEY = os.getenv("API_KEY")
owm = OWM(API_KEY)
mgr = owm.weather_manager()
try:
    observation = mgr.weather_at_place(location)
    w = observation.weather
    weather_status = w.detailed_status
    weather_wind = w.wind()
    weather_humidity = w.humidity
    weather_temperature = w.temperature('celsius')['temp']

    forecast = mgr.forecast_at_place(location,'3h')
    f = forecast.forecast.weathers
    forecast_weather = forecast.forecast.weathers[0] 
    forecast_status = forecast_weather.detailed_status 
    forecast_wind = forecast_weather.wind()
    forecast_humidity = forecast_weather.humidity
    forecast_temperature = forecast_weather.temperature('celsius')['temp']
    print(f'Current weather in {location}:\nStatus: {weather_status}\nTemperature: {weather_temperature}°C\nWind: {weather_wind}\nHumidity: {weather_humidity}%')
    print(f'Forecast for {location} in 3 hours:\nStatus: {forecast_status}\nTemperature: {forecast_temperature}°C\nWind: {forecast_wind}\nHumidity: {forecast_humidity}%')
except:
    print('Error: Could not retrieve weather data. Please check the location and try again.')



