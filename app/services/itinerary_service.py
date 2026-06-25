"""
itinerary_service.py

This module handles:
1. Flight selection
2. Hotel recommendation
3. Tourist attraction planning
4. Weather integration
5. Budget estimation
6. Day-wise itinerary generation

Used by:
- LangChain Agent
- Streamlit Frontend
"""

# -----------------------------------
# IMPORT REQUIRED TOOLS
# -----------------------------------

from app.tools.flight_tool import (
    search_flights,
    get_cheapest_flight
)

from app.tools.hotel_tool import (
    search_hotels,
    recommend_best_hotel
)

from app.tools.places_tool import (
    search_places,
    recommend_top_places
)

from app.tools.weather_tool import (
    get_weather_forecast,
    interpret_weather_code
)

from app.tools.budget_tool import (
    calculate_total_budget
)


# -----------------------------------
# GENERATE DAY-WISE ITINERARY
# -----------------------------------

def generate_daywise_itinerary(
    recommended_places,
    total_days
):
    """
    Create day-wise itinerary.

    Args:
        recommended_places (list):
            List of recommended places

        total_days (int):
            Number of travel days

    Returns:
        dict: Day-wise itinerary
    """

    itinerary = {}

    place_index = 0

    for day in range(total_days):

        day_key = f"Day {day + 1}"

        itinerary[day_key] = []

        # Add 2 places per day
        for _ in range(2):

            if place_index < len(recommended_places):

                place = recommended_places[
                    place_index
                ]

                # If place is dictionary
                if isinstance(place, dict):

                    itinerary[day_key].append(

                        place.get(
                            "name",
                            "Unknown Place"
                        )
                    )

                # If place is string
                else:

                    itinerary[day_key].append(
                        str(place)
                    )

                place_index += 1

    return itinerary


# -----------------------------------
# GENERATE COMPLETE TRIP PLAN
# -----------------------------------

def generate_trip_plan(
    source_city,
    destination_city,
    total_days
):
    """
    Generate complete travel itinerary.

    Args:
        source_city (str): Departure city
        destination_city (str): Destination city
        total_days (int): Trip duration

    Returns:
        dict: Complete trip details
    """

    # -----------------------------------
    # FLIGHT SELECTION
    # -----------------------------------

    flights = search_flights(
        source_city,
        destination_city
    )

    selected_flight = get_cheapest_flight(
        flights
    )

    # Fallback flight
    if selected_flight is None:

        selected_flight = {

            "airline": "No Flight Available",

            "price": 0,

            "departure_time": "N/A"
        }

    # -----------------------------------
    # HOTEL RECOMMENDATION
    # -----------------------------------

    hotels = search_hotels(
        destination_city
    )

    selected_hotel = recommend_best_hotel(
        hotels
    )

    # Fallback hotel
    if selected_hotel is None:

        selected_hotel = {

            "name": "No Hotel Available",

            "stars": 0,

            "price_per_night": 0
        }

    # -----------------------------------
    # TOURIST ATTRACTIONS
    # -----------------------------------

    places = search_places(
        destination_city
    )

    recommended_places = (
        recommend_top_places(
            places,
            top_n=(total_days * 2)
        )
    )

    # Fallback places
    if not recommended_places:

        recommended_places = [

            {
                "name": "City Exploration"
            },

            {
                "name": "Local Food Tour"
            },

            {
                "name": "Shopping & Leisure"
            }
        ]

    # -----------------------------------
    # WEATHER FORECAST
    # -----------------------------------

    try:

        weather_data = get_weather_forecast(
            destination_city
        )

    except Exception:

        weather_data = {}

    # -----------------------------------
    # WEATHER SUMMARY
    # -----------------------------------

    weather_summary = []

    try:

        weather_daily = weather_data.get(
            "daily",
            {}
        )

        weather_codes = weather_daily.get(
            "weathercode",
            [0] * total_days
        )

        temperatures = weather_daily.get(
            "temperature_2m_max",
            [30] * total_days
        )

        for day in range(total_days):

            # Safe weather code
            if day < len(weather_codes):

                weather_condition = (
                    interpret_weather_code(
                        weather_codes[day]
                    )
                )

            else:

                weather_condition = "Sunny"

            # Safe temperature
            if day < len(temperatures):

                temperature = temperatures[day]

            else:

                temperature = 30

            weather_summary.append({

                "day": f"Day {day + 1}",

                "condition": str(
                    weather_condition
                ),

                "temperature": temperature
            })

    except Exception:

        # Full fallback weather
        for day in range(total_days):

            weather_summary.append({

                "day": f"Day {day + 1}",

                "condition": "Sunny",

                "temperature": 30
            })

    # -----------------------------------
    # DAY-WISE ITINERARY
    # -----------------------------------

    itinerary = generate_daywise_itinerary(
        recommended_places,
        total_days
    )

    # -----------------------------------
    # BUDGET ESTIMATION
    # -----------------------------------

    budget = calculate_total_budget(

        flight_price=selected_flight["price"],

        hotel_price_per_night=(
            selected_hotel["price_per_night"]
        ),

        total_days=total_days
    )

    # -----------------------------------
    # RETURN STRUCTURED OUTPUT
    # -----------------------------------

    return {

        "source_city": source_city,

        "destination_city": destination_city,

        "trip_duration": total_days,

        "flight": selected_flight,

        "hotel": selected_hotel,

        "places": recommended_places,

        "weather": weather_summary,

        "itinerary": itinerary,

        "budget": budget
    }


# -----------------------------------
# TESTING SECTION
# -----------------------------------

if __name__ == "__main__":

    print("\nGenerating Travel Itinerary...\n")

    source = "Bangalore"

    destination = "Goa"

    total_days = 3

    trip = generate_trip_plan(

        source,

        destination,

        total_days
    )

    print(trip)