"""
travel_agent.py

This module creates:
1. LangChain Tool Integration
2. Dynamic AI Travel Planner
3. Trip Detail Extraction
4. Complete Itinerary Generation

Used by:
- Streamlit Frontend
"""

# -----------------------------------
# IMPORT REQUIRED LIBRARIES
# -----------------------------------

import os
import re


from dotenv import load_dotenv

from langchain.tools import Tool

from langchain_groq import ChatGroq


# -----------------------------------
# IMPORT PROJECT SERVICES
# -----------------------------------

from app.services.itinerary_service import (
    generate_trip_plan
)


# -----------------------------------
# LOAD ENVIRONMENT VARIABLES
# -----------------------------------

load_dotenv()

# Get Groq API key
groq_api_key = os.getenv("GROQ_API_KEY")


# -----------------------------------
# INITIALIZE LLM
# -----------------------------------

llm = ChatGroq(

    groq_api_key=groq_api_key,

    model_name="llama-3.1-8b-instant",

    temperature=0.3
)


# -----------------------------------
# EXTRACT TRAVEL DETAILS
# -----------------------------------

def extract_trip_details(user_query):
    """
    Extract source city, destination city,
    and trip duration from user query.

    Args:
        user_query (str): User travel request

    Returns:
        dict: Extracted trip details
    """

    # Default values
    source_city = "Bangalore"

    destination_city = "Goa"

    total_days = 3

    # -----------------------------------
    # EXTRACT DAYS
    # -----------------------------------

    day_match = re.search(

        r'(\d+)[-\s]?day',

        user_query.lower()
    )

    if day_match:

        total_days = int(
            day_match.group(1)
        )

    # -----------------------------------
    # EXTRACT SOURCE & DESTINATION
    # -----------------------------------

    route_match = re.search(

        r'from\s+(.*?)\s+to\s+(.*)',

        user_query.lower()
    )

    if route_match:

        source_city = (
            route_match.group(1)
            .strip()
            .title()
        )

        destination_city = (
            route_match.group(2)
            .strip()
            .title()
        )

    else:

        destination_match = re.search(

            r'trip to\s+(.*)',

            user_query.lower()
        )

        if destination_match:

            destination_city = (
                destination_match.group(1)
                .strip()
                .title()
            )

    return {

        "source_city": source_city,

        "destination_city": destination_city,

        "total_days": total_days
    }


# -----------------------------------
# MAIN TRAVEL PLANNER FUNCTION
# -----------------------------------

def travel_planner_tool(user_query):
    """
    Generate complete travel itinerary.

    Args:
        user_query (str): User query

    Returns:
        str: Formatted travel plan
    """

    try:

        # -----------------------------------
        # EXTRACT TRIP DETAILS
        # -----------------------------------

        trip_details = extract_trip_details(
            user_query
        )

        source_city = (
            trip_details["source_city"]
        )

        destination_city = (
            trip_details["destination_city"]
        )

        total_days = (
            trip_details["total_days"]
        )

        # -----------------------------------
        # GENERATE TRIP PLAN
        # -----------------------------------

        trip = generate_trip_plan(

            source_city,

            destination_city,

            total_days
        )

        # -----------------------------------
        # SAFE EXTRACTION
        # -----------------------------------

        flight = trip.get("flight", {})

        hotel = trip.get("hotel", {})

        budget = trip.get("budget", {})

        itinerary = trip.get("itinerary", {})

        weather = trip.get("weather", [])

        # -----------------------------------
        # FORMAT WEATHER
        # -----------------------------------

        weather_text = ""

        if isinstance(weather, list):

            for day_weather in weather:

                if isinstance(day_weather, dict):

                    day = day_weather.get(
                        "day",
                        "Unknown Day"
                    )

                    condition = day_weather.get(
                        "condition",
                        "Sunny"
                    )

                    temperature = day_weather.get(
                        "temperature",
                        30
                    )

                    weather_text += (

                        f"{day}: "

                        f"{condition} "

                        f"({temperature}°C)\n"
                    )

                else:

                    weather_text += (
                        f"{str(day_weather)}\n"
                    )

        else:

            weather_text = (
                "Weather unavailable\n"
            )

        # -----------------------------------
        # FORMAT ITINERARY
        # -----------------------------------

        itinerary_text = ""

        if isinstance(itinerary, dict):

            for day, places in itinerary.items():

                if isinstance(places, list):

                    formatted_places = (
                        ", ".join(
                            [str(p) for p in places]
                        )
                    )

                else:

                    formatted_places = str(places)

                itinerary_text += (
                    f"{day}: "
                    f"{formatted_places}\n"
                )

        else:

            itinerary_text = (
                "Itinerary unavailable\n"
            )

        # -----------------------------------
        # FINAL RESPONSE
        # -----------------------------------

        final_response = f"""

==================================================
YOUR {total_days}-DAY TRIP TO {destination_city.upper()}
==================================================

FROM:
{source_city}

--------------------------------------------------
FLIGHT SELECTED
--------------------------------------------------

Airline:
{flight.get('airline', 'Not Available')}

Price:
₹{flight.get('price', 0)}

Departure Time:
{flight.get('departure_time', 'N/A')}

--------------------------------------------------
HOTEL RECOMMENDED
--------------------------------------------------

Hotel Name:
{hotel.get('name', 'Not Available')}

Star Rating:
{hotel.get('stars', 0)} Star

Price Per Night:
₹{hotel.get('price_per_night', 0)}

--------------------------------------------------
WEATHER FORECAST
--------------------------------------------------

{weather_text}

--------------------------------------------------
DAY-WISE ITINERARY
--------------------------------------------------

{itinerary_text}

--------------------------------------------------
ESTIMATED BUDGET
--------------------------------------------------

Flight Cost:
₹{budget.get('flight_cost', 0)}

Hotel Cost:
₹{budget.get('hotel_cost', 0)}

Food Expense:
₹{budget.get('food_cost', 0)}

Transport Expense:
₹{budget.get('transport_cost', 0)}

--------------------------------------------------
TOTAL TRIP COST
--------------------------------------------------

₹{budget.get('total_cost', 0)}

==================================================

"""

        return final_response

    except Exception as error:

        return f"""

Travel Planner Error

Reason:
{str(error)}

Please try another city combination.
"""


# -----------------------------------
# CREATE LANGCHAIN TOOL
# -----------------------------------

travel_tool = Tool(

    name="Travel Planner Tool",

    func=travel_planner_tool,

    description=(
        "Generate complete travel itineraries "
        "including flights, hotels, "
        "weather, attractions, and budget."
    )
)


# -----------------------------------
# TESTING SECTION
# -----------------------------------

if __name__ == "__main__":

    print("\nStarting AI Travel Planner...\n")

    query = (
        "Plan a 3-day trip from Bangalore to Goa"
    )

    response = travel_planner_tool(query)

    print("\nFINAL RESPONSE")
    print(response)