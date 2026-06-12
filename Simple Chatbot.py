# Importing required libraries for requests and time conversion
import warnings
warnings.filterwarnings('ignore')
import requests
from datetime import datetime

# Defining function for getting weather from city
def get_weather(city, api_key):
    # Sending request to OpenWeatherMap API
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}

    try:
        # Getting response from API
        response = requests.get(url, params=params)
        # Checking for error in response
        response.raise_for_status()
        # Converting response to JSON
        data = response.json()

        # Extracting basic weather information
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        description = data["weather"][0]["description"].capitalize()
        visibility = data.get("visibility", 0) / 1000  
        country = data["sys"]["country"]

        # Converting sunrise and sunset times to readable format
        sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime('%H:%M')
        sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime('%H:%M')

        # Adding simple tips based on weather
        tip = ""
        if temperature < 10:
            tip = "Tip: Wear a warm jacket"
        elif temperature > 30:
            tip = "Tip: Stay hydrated and cool"
        elif "rain" in description.lower():
            tip = "Tip: Carry an umbrella"

        # Creating complete formatted weather report
        report = (
            f"Weather in {city.title()}, {country}:\n"
            f"Temperature: {temperature}°C\n"
            f"Feels Like: {feels_like}°C\n"
            f"Humidity: {humidity}%\n"
            f"Wind Speed: {wind_speed} m/s\n"
            f"Visibility: {visibility} km\n"
            f"Condition: {description}\n"
            f"Sunrise: {sunrise} | Sunset: {sunset}\n"
            f"{tip}"
        )

        # Returning the weather report
        return report

    except requests.exceptions.HTTPError:
        # Showing message when city not found
        return "City not found or API request failed Please check the city name"
    except requests.exceptions.RequestException:
        # Showing message when network fails
        return "Network error occurred Please check your internet connection"

# Defining function for running interactive weather chatbot
def weather_chatbot():
    # Setting API key for requests
    api_key = "5acc01d3c33e6da1c65bc071f5896783"

    # Starting loop to ask user for input
    while True:
        # Asking user for city name
        city = input("Enter a city name: ").strip()
        # Checking if user wants to quit
        if city.lower() == "quit":
            break

        # Getting weather report for user input
        report = get_weather(city, api_key)
        # Showing the weather report
        print(report)


# Running chatbot when program starts
if __name__ == "__main__":
    # Starting the chatbot
    weather_chatbot()