"""
weather_tool.py

This module handles:
1. City to coordinate conversion
2. Real-time weather fetching
3. Weather forecast formatting
4. API error handling

Uses:
- Open-Meteo Geocoding API
- Open-Meteo Weather API

Used by:
- LangChain Travel Agent
- Travel Itinerary Planner
"""

# Import required libraries
import requests


# -----------------------------------
# GET CITY COORDINATES
# -----------------------------------

def get_city_coordinates(city_name):
    """
    Convert city name into latitude and longitude.

    Args:
        city_name (str): Name of city

    Returns:
        tuple: (latitude, longitude)
    """

    # Geocoding API URL
    geocoding_url = (
        "https://geocoding-api.open-meteo.com/v1/search"
    )

    # Query parameters
    params = {
        "name": city_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        # Send API request
        response = requests.get(
            geocoding_url,
            params=params
        )

        # Convert response to JSON
        data = response.json()

        # Check if results exist
        if "results" not in data:

            print(f"No coordinates found for {city_name}")
            return None

        # Extract coordinates
        result = data["results"][0]

        latitude = result["latitude"]
        longitude = result["longitude"]

        return latitude, longitude

    except Exception as error:

        print(f"Error fetching coordinates: {error}")
        return None


# -----------------------------------
# GET WEATHER FORECAST
# -----------------------------------

def get_weather_forecast(city_name):
    """
    Fetch weather forecast for a city.

    Args:
        city_name (str): City name

    Returns:
        dict: Weather forecast data
    """

    # Get city coordinates
    coordinates = get_city_coordinates(city_name)

    # Handle invalid city
    if not coordinates:
        return None

    latitude, longitude = coordinates

    # Weather API URL
    weather_url = (
        "https://api.open-meteo.com/v1/forecast"
    )

    # Query parameters
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "weathercode"
        ),
        "timezone": "auto"
    }

    try:
        # Send API request
        response = requests.get(
            weather_url,
            params=params
        )

        # Convert response into JSON
        weather_data = response.json()

        return weather_data

    except Exception as error:

        print(f"Error fetching weather data: {error}")
        return None


# -----------------------------------
# WEATHER CODE INTERPRETER
# -----------------------------------

def interpret_weather_code(weather_code):
    """
    Convert weather code into readable condition.

    Args:
        weather_code (int): Weather code

    Returns:
        str: Weather description
    """

    weather_conditions = {

        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",

        45: "Fog",
        48: "Depositing Rime Fog",

        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Dense Drizzle",

        61: "Slight Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",

        71: "Slight Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",

        95: "Thunderstorm"
    }

    return weather_conditions.get(
        weather_code,
        "Unknown Weather"
    )


# -----------------------------------
# DISPLAY WEATHER FORECAST
# -----------------------------------

def display_weather_forecast(city_name, weather_data):
    """
    Display formatted weather forecast.

    Args:
        city_name (str): City name
        weather_data (dict): Weather API response
    """

    if not weather_data:

        print("Weather data unavailable.")
        return

    print(f"\nWeather Forecast for {city_name}")
    print("-" * 50)

    daily_data = weather_data["daily"]

    dates = daily_data["time"]
    max_temps = daily_data["temperature_2m_max"]
    min_temps = daily_data["temperature_2m_min"]
    weather_codes = daily_data["weathercode"]

    # Display each day's forecast
    for index in range(len(dates)):

        weather_condition = interpret_weather_code(
            weather_codes[index]
        )

        print(f"\nDay {index + 1}")
        print(f"Date         : {dates[index]}")
        print(f"Condition    : {weather_condition}")
        print(f"Max Temp     : {max_temps[index]}°C")
        print(f"Min Temp     : {min_temps[index]}°C")


# -----------------------------------
# TESTING SECTION
# -----------------------------------

if __name__ == "__main__":

    print("\nFetching Weather Forecast...\n")

    # Example city
    city = "Goa"

    # Fetch weather data
    forecast = get_weather_forecast(city)

    # Display weather forecast
    display_weather_forecast(city, forecast)