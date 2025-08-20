# Task 3 - Weather App (OIBSIP Internship)

This project is part of my *Oasis Infobyte Internship (OIBSIP)*.  
In this task, I created a *Weather App* using *Python* that fetches real-time weather data using the *OpenWeatherMap API*.

---

## Project Description
The program allows users to enter a *city name* and retrieves:
- Temperature (°C)  
- Humidity (%)  
- Weather description  

It uses the *requests library* in Python to fetch data from the *OpenWeatherMap API*.

---

## Features
- Input city name from user  
- Fetches *temperature, humidity, and weather condition*  
- Displays result in a clean format  
- Handles invalid city names gracefully  

---

## Code Example
```python
import requests

def get_weather(city_name):
    api_key = "your_api_key_here"
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    params = {
        'q': city_name,
        'appid': api_key,
        'units': 'metric'
    }
    
    response = requests.get(base_url, params=params)
    data = response.json()
    
    if data['cod'] == 200:
        print("City:", data['name'])
        print("Temperature:", data['main']['temp'], "°C")
        print("Humidity:", data['main']['humidity'], "%")
        print("Weather:", data['weather'][0]['description'])
    else:
        print("City not found. Please try again.")

city = input("Enter city name: ")
get_weather(city)
