"""
places_tool.py

This module handles:
1. Loading tourist places dataset
2. Searching attractions by city
3. Filtering attractions by type
4. Ranking attractions by rating
5. Recommending top places

Used by:
- LangChain Travel Agent
- Itinerary Generation System
"""

# Import required libraries
import json


# -----------------------------------
# LOAD PLACES DATASET
# -----------------------------------

try:
    # Open and load places dataset
    with open("app/data/places.json", "r") as file:
        places_data = json.load(file)

except FileNotFoundError:
    print("Error: places.json file not found.")
    places_data = []

except json.JSONDecodeError:
    print("Error: Invalid JSON format in places dataset.")
    places_data = []


# -----------------------------------
# SEARCH PLACES BY CITY
# -----------------------------------

def search_places(city):
    """
    Search tourist attractions in a city.

    Args:
        city (str): City name

    Returns:
        list: Matching attractions
    """

    matching_places = []

    # Iterate through all places
    for place in places_data:

        # Match city name
        if place["city"].lower() == city.lower():

            matching_places.append(place)

    return matching_places


# -----------------------------------
# FILTER PLACES BY TYPE
# -----------------------------------

def filter_places_by_type(places, place_type):
    """
    Filter attractions based on category/type.

    Args:
        places (list): List of places
        place_type (str): Attraction type

    Returns:
        list: Filtered attractions
    """

    filtered_places = []

    for place in places:

        if place["type"].lower() == place_type.lower():

            filtered_places.append(place)

    return filtered_places


# -----------------------------------
# SORT PLACES BY RATING
# -----------------------------------

def sort_places_by_rating(places):
    """
    Sort attractions by rating (highest first).

    Args:
        places (list): Place list

    Returns:
        list: Sorted places
    """

    sorted_places = sorted(
        places,
        key=lambda place: place["rating"],
        reverse=True
    )

    return sorted_places


# -----------------------------------
# GET TOP RECOMMENDED PLACES
# -----------------------------------

def recommend_top_places(places, top_n=5):
    """
    Recommend top-rated tourist places.

    Args:
        places (list): Place list
        top_n (int): Number of places to recommend

    Returns:
        list: Top recommended attractions
    """

    # Sort places by rating
    sorted_places = sort_places_by_rating(places)

    # Return top places
    return sorted_places[:top_n]


# -----------------------------------
# DISPLAY PLACE DETAILS
# -----------------------------------

def display_place_details(place):
    """
    Display formatted tourist place details.

    Args:
        place (dict): Place details
    """

    print("\nPlace Details")
    print("-" * 40)

    print(f"Place ID   : {place['place_id']}")
    print(f"Place Name : {place['name']}")
    print(f"City       : {place['city']}")
    print(f"Type       : {place['type']}")
    print(f"Rating     : {place['rating']}")


# -----------------------------------
# DISPLAY MULTIPLE PLACES
# -----------------------------------

def display_places(places):
    """
    Display multiple tourist attractions.

    Args:
        places (list): List of attractions
    """

    if not places:
        print("No attractions available.")
        return

    for index, place in enumerate(places, start=1):

        print(f"\nAttraction {index}")
        display_place_details(place)


# -----------------------------------
# TESTING SECTION
# -----------------------------------

if __name__ == "__main__":

    print("\nSearching Tourist Attractions...\n")

    # Example user inputs
    city_name = "Goa"

    # Optional attraction type
    preferred_type = "beach"

    # Step 1: Search attractions in city
    city_places = search_places(city_name)

    print(
        f"Total attractions found in {city_name}: "
        f"{len(city_places)}"
    )

    # Step 2: Filter by attraction type
    filtered_places = filter_places_by_type(
        city_places,
        preferred_type
    )

    print(
        f"{preferred_type.title()} attractions found: "
        f"{len(filtered_places)}"
    )

    # Step 3: Get top recommendations
    top_places = recommend_top_places(
        filtered_places,
        top_n=3
    )

    print("\nTop Recommended Attractions:")

    # Step 4: Display recommendations
    display_places(top_places)