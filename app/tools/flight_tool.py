"""
flight_tool.py

This module handles:
1. Loading flight data
2. Searching flights
3. Finding cheapest flight
4. Calculating flight duration

Used by:
- LangChain Agent
- Travel Planning System
"""

# Import required libraries
import json
from datetime import datetime


# -------------------------------
# LOAD FLIGHT DATASET
# -------------------------------

try:
    # Open and load flights dataset
    with open("app/data/flights.json", "r") as file:
        flights_data = json.load(file)

except FileNotFoundError:
    print("Error: flights.json file not found.")
    flights_data = []

except json.JSONDecodeError:
    print("Error: Invalid JSON format in flights dataset.")
    flights_data = []


# -------------------------------
# SEARCH FLIGHTS FUNCTION
# -------------------------------

def search_flights(source, destination):
    """
    Search flights between source and destination cities.

    Args:
        source (str): Departure city
        destination (str): Arrival city

    Returns:
        list: Matching flights
    """

    matching_flights = []

    # Iterate through all flights
    for flight in flights_data:

        # Compare source and destination
        if (
            flight["from"].lower() == source.lower()
            and flight["to"].lower() == destination.lower()
        ):

            matching_flights.append(flight)

    return matching_flights


# -------------------------------
# GET CHEAPEST FLIGHT
# -------------------------------

def get_cheapest_flight(flights):
    """
    Find the cheapest flight from available options.

    Args:
        flights (list): List of flight dictionaries

    Returns:
        dict: Cheapest flight details
    """

    # Handle empty flight list
    if not flights:
        return None

    # Find minimum price flight
    cheapest_flight = min(
        flights,
        key=lambda flight: flight["price"]
    )

    return cheapest_flight


# -------------------------------
# CALCULATE FLIGHT DURATION
# -------------------------------

def calculate_flight_duration(departure_time, arrival_time):
    """
    Calculate total flight duration.

    Args:
        departure_time (str): Flight departure time
        arrival_time (str): Flight arrival time

    Returns:
        str: Duration in hours and minutes
    """

    # Convert ISO string to datetime object
    departure = datetime.fromisoformat(departure_time)
    arrival = datetime.fromisoformat(arrival_time)

    # Calculate duration
    duration = arrival - departure

    return str(duration)


# -------------------------------
# DISPLAY FLIGHT DETAILS
# -------------------------------

def display_flight_details(flight):
    """
    Print formatted flight details.

    Args:
        flight (dict): Flight information
    """

    if not flight:
        print("No flight available.")
        return

    print("\nFlight Details")
    print("-" * 40)

    print(f"Flight ID      : {flight['flight_id']}")
    print(f"Airline        : {flight['airline']}")
    print(f"From           : {flight['from']}")
    print(f"To             : {flight['to']}")
    print(f"Departure Time : {flight['departure_time']}")
    print(f"Arrival Time   : {flight['arrival_time']}")
    print(f"Price          : ₹{flight['price']}")

    # Calculate and print duration
    duration = calculate_flight_duration(
        flight["departure_time"],
        flight["arrival_time"]
    )

    print(f"Duration       : {duration}")


# -------------------------------
# TESTING SECTION
# -------------------------------

if __name__ == "__main__":

    print("\nSearching Flights...\n")

    # Example search
    source_city = "Bangalore"
    destination_city = "Goa"

    # Search matching flights
    available_flights = search_flights(
        source_city,
        destination_city
    )

    # Print total flights found
    print(
        f"Flights found from "
        f"{source_city} to {destination_city}: "
        f"{len(available_flights)}"
    )

    # Get cheapest flight
    cheapest_flight = get_cheapest_flight(
        available_flights
    )

    # Display cheapest flight
    print("\nCheapest Flight Selected:")
    display_flight_details(cheapest_flight)