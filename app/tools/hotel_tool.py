"""
hotel_tool.py

This module handles:
1. Loading hotel dataset
2. Searching hotels by city
3. Budget filtering
4. Amenity filtering
5. Hotel recommendation

Used by:
- LangChain Travel Agent
- Travel Planning Assistant
"""

# Import required libraries
import json


# -----------------------------------
# LOAD HOTEL DATASET
# -----------------------------------

try:
    # Open and load hotel dataset
    with open("app/data/hotels.json", "r") as file:
        hotels_data = json.load(file)

except FileNotFoundError:
    print("Error: hotels.json file not found.")
    hotels_data = []

except json.JSONDecodeError:
    print("Error: Invalid JSON format in hotels dataset.")
    hotels_data = []


# -----------------------------------
# SEARCH HOTELS BY CITY
# -----------------------------------

def search_hotels(city):
    """
    Search hotels in a given city.

    Args:
        city (str): City name

    Returns:
        list: Matching hotels
    """

    matching_hotels = []

    # Iterate through all hotels
    for hotel in hotels_data:

        # Match city name
        if hotel["city"].lower() == city.lower():

            matching_hotels.append(hotel)

    return matching_hotels


# -----------------------------------
# FILTER HOTELS BY MAX BUDGET
# -----------------------------------

def filter_hotels_by_budget(hotels, max_budget):
    """
    Filter hotels within user budget.

    Args:
        hotels (list): Hotel list
        max_budget (int): Maximum budget per night

    Returns:
        list: Budget-friendly hotels
    """

    filtered_hotels = []

    # Filter based on price
    for hotel in hotels:

        if hotel["price_per_night"] <= max_budget:

            filtered_hotels.append(hotel)

    return filtered_hotels


# -----------------------------------
# FILTER HOTELS BY AMENITIES
# -----------------------------------

def filter_hotels_by_amenities(hotels, required_amenities):
    """
    Filter hotels based on amenities.

    Args:
        hotels (list): Hotel list
        required_amenities (list): Required amenities

    Returns:
        list: Hotels matching amenities
    """

    filtered_hotels = []

    for hotel in hotels:

        hotel_amenities = [
            amenity.lower()
            for amenity in hotel["amenities"]
        ]

        # Check if all required amenities exist
        if all(
            amenity.lower() in hotel_amenities
            for amenity in required_amenities
        ):

            filtered_hotels.append(hotel)

    return filtered_hotels


# -----------------------------------
# GET BEST HOTEL RECOMMENDATION
# -----------------------------------

def recommend_best_hotel(hotels):
    """
    Recommend best hotel based on:
    1. Highest star rating
    2. Lowest price among top-rated hotels

    Args:
        hotels (list): Hotel list

    Returns:
        dict: Recommended hotel
    """

    if not hotels:
        return None

    # Sort by:
    # Higher stars first
    # Lower price second
    sorted_hotels = sorted(
        hotels,
        key=lambda hotel: (
            -hotel["stars"],
            hotel["price_per_night"]
        )
    )

    return sorted_hotels[0]


# -----------------------------------
# DISPLAY HOTEL DETAILS
# -----------------------------------

def display_hotel_details(hotel):
    """
    Display formatted hotel information.

    Args:
        hotel (dict): Hotel details
    """

    if not hotel:
        print("No hotel available.")
        return

    print("\nHotel Details")
    print("-" * 40)

    print(f"Hotel ID        : {hotel['hotel_id']}")
    print(f"Hotel Name      : {hotel['name']}")
    print(f"City            : {hotel['city']}")
    print(f"Star Rating     : {hotel['stars']} Star")
    print(f"Price Per Night : ₹{hotel['price_per_night']}")

    # Convert amenities list into readable string
    amenities = ", ".join(hotel["amenities"])

    print(f"Amenities       : {amenities}")


# -----------------------------------
# TESTING SECTION
# -----------------------------------

if __name__ == "__main__":

    print("\nSearching Hotels...\n")

    # Example user inputs
    city_name = "Goa"
    maximum_budget = 3000

    required_amenities = [
        "wifi",
        "pool"
    ]

    # Step 1: Search hotels
    city_hotels = search_hotels(city_name)

    print(
        f"Hotels found in {city_name}: "
        f"{len(city_hotels)}"
    )

    # Step 2: Apply budget filter
    budget_hotels = filter_hotels_by_budget(
        city_hotels,
        maximum_budget
    )

    print(
        f"Hotels within budget ₹{maximum_budget}: "
        f"{len(budget_hotels)}"
    )

    # Step 3: Filter by amenities
    amenity_hotels = filter_hotels_by_amenities(
        budget_hotels,
        required_amenities
    )

    print(
        f"Hotels with required amenities: "
        f"{len(amenity_hotels)}"
    )

    # Step 4: Recommend best hotel
    recommended_hotel = recommend_best_hotel(
        amenity_hotels
    )

    print("\nRecommended Hotel:")
    display_hotel_details(recommended_hotel)