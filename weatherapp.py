import requests

API_KEY = 'YOUR_API_KEY_HERE'
BASE_URL = 'http://api.openweathermap.org/data/2.5/weather'

def get_weather(location):
    params = {
        'q': location,
        'appid': API_KEY,
        'units': 'metric'
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code == 200:
        print(f"\nWeather in {data['name']}, {data['sys']['country']}:")
        print(f"🌡️  Temperature: {data['main']['temp']}°C")
        print(f"💧 Humidity: {data['main']['humidity']}%")
        print(f"🌤️  Condition: {data['weather'][0]['description'].capitalize()}")
    else:
        print(f"Error: {data.get('message', 'Unable to fetch weather data')}")

if __name__ == '__main__':
    location = input("Enter city or ZIP code: ")
    get_weather(location)