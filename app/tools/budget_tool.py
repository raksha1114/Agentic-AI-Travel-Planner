"""
budget_tool.py

This module handles:
1. Flight cost calculation
2. Hotel expense calculation
3. Food expense estimation
4. Local transport estimation
5. Total trip budget calculation

Used by:
- LangChain Travel Agent
- Itinerary Generator
"""

# -----------------------------------
# FOOD & TRANSPORT DEFAULTS
# -----------------------------------

# Estimated food expense per day
FOOD_COST_PER_DAY = 800

# Estimated local transport cost per day
LOCAL_TRANSPORT_PER_DAY = 500


# -----------------------------------
# CALCULATE HOTEL COST
# -----------------------------------

def calculate_hotel_cost(
    hotel_price_per_night,
    total_days
):
    """
    Calculate total hotel expense.

    Args:
        hotel_price_per_night (int): Hotel price
        total_days (int): Trip duration

    Returns:
        int: Total hotel cost
    """

    total_hotel_cost = (
        hotel_price_per_night * total_days
    )

    return total_hotel_cost


# -----------------------------------
# CALCULATE FOOD COST
# -----------------------------------

def calculate_food_cost(total_days):
    """
    Estimate food expenses.

    Args:
        total_days (int): Trip duration

    Returns:
        int: Total food expense
    """

    total_food_cost = (
        FOOD_COST_PER_DAY * total_days
    )

    return total_food_cost


# -----------------------------------
# CALCULATE LOCAL TRANSPORT COST
# -----------------------------------

def calculate_local_transport_cost(
    total_days
):
    """
    Estimate local travel expenses.

    Args:
        total_days (int): Trip duration

    Returns:
        int: Local transport expense
    """

    total_transport_cost = (
        LOCAL_TRANSPORT_PER_DAY * total_days
    )

    return total_transport_cost


# -----------------------------------
# CALCULATE COMPLETE TRIP BUDGET
# -----------------------------------

def calculate_total_budget(
    flight_price,
    hotel_price_per_night,
    total_days
):
    """
    Calculate complete trip budget.

    Args:
        flight_price (int): Flight cost
        hotel_price_per_night (int): Hotel cost/night
        total_days (int): Trip duration

    Returns:
        dict: Budget breakdown
    """

    # Hotel expense
    hotel_cost = calculate_hotel_cost(
        hotel_price_per_night,
        total_days
    )

    # Food expense
    food_cost = calculate_food_cost(
        total_days
    )

    # Local transport expense
    transport_cost = (
        calculate_local_transport_cost(
            total_days
        )
    )

    # Total trip expense
    total_trip_cost = (

        flight_price
        + hotel_cost
        + food_cost
        + transport_cost
    )

    # Return structured budget
    return {

        "flight_cost": flight_price,

        "hotel_cost": hotel_cost,

        "food_cost": food_cost,

        "transport_cost": transport_cost,

        "total_cost": total_trip_cost
    }


# -----------------------------------
# DISPLAY BUDGET BREAKDOWN
# -----------------------------------

def display_budget_breakdown(
    budget_data
):
    """
    Display formatted budget breakdown.

    Args:
        budget_data (dict): Budget details
    """

    print("\nTrip Budget Breakdown")
    print("-" * 45)

    print(
        f"Flight Cost       : "
        f"₹{budget_data['flight_cost']}"
    )

    print(
        f"Hotel Cost        : "
        f"₹{budget_data['hotel_cost']}"
    )

    print(
        f"Food Expense      : "
        f"₹{budget_data['food_cost']}"
    )

    print(
        f"Local Transport   : "
        f"₹{budget_data['transport_cost']}"
    )

    print("-" * 45)

    print(
        f"Total Trip Budget : "
        f"₹{budget_data['total_cost']}"
    )


# -----------------------------------
# TESTING SECTION
# -----------------------------------

if __name__ == "__main__":

    print("\nCalculating Trip Budget...\n")

    # Example inputs
    flight_price = 4800

    hotel_price_per_night = 3200

    total_days = 3

    # Calculate budget
    budget = calculate_total_budget(
        flight_price,
        hotel_price_per_night,
        total_days
    )

    # Display budget
    display_budget_breakdown(budget)