import requests

def get_weather(city_name):
    api_key = "9eea69a25a5dcd1fe0144c59bb3a9781"
    base_url = "http://api.openweathermap.org/data/2.5/weather"

    params = {
        'q' : city_name,
        'appid' : api_key,
        'units' : 'metric'
    }

    response = requests.get(base_url , params = params)
    data = response.json()

    if data['cod'] == 200:
        print("City:", data['main']['temp'], "C")
        print("Temperature:", data['main']['humidity'], "%")
        print("Humidity:", data['main']['humidity'], "%")
        print("Weather:", data['weather'][0]['description'])
    else:
        print("City not found. Please try again.")

city = input("Enter city name: ")
get_weather(city)
