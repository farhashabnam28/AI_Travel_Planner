import requests

API_KEY = "4ddcce527fb912dd9e4ef91bc48a34d7"


def get_weather(city):

    # API URL
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    # Request weather data
    response = requests.get(url)

    # Convert to JSON
    data = response.json()

    # Check if city found
    if response.status_code == 200:

        weather_info = {

            "temperature": data["main"]["temp"],

            "weather": data["weather"][0]["description"],

            "humidity": data["main"]["humidity"]

        }

        return weather_info

    else:

        return {

            "temperature": "N/A",

            "weather": "City not found",

            "humidity": "N/A"

        }