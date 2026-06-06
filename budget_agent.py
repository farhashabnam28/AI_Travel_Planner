import pandas as pd

def estimate_budget(recommendations, budget, days):

    # Convert recommendations to dataframe
    results = pd.DataFrame(recommendations)

    # If no results
    if results.empty:

        return {
            "total_cost": 0,
            "budget_type": "Unknown"
        }

    # Convert fees to numeric
    results["Entrance Fee in INR"] = pd.to_numeric(
        results["Entrance Fee in INR"],
        errors="coerce"
    ).fillna(0)

    # Attraction fees
    attraction_cost = results[
        "Entrance Fee in INR"
    ].sum()

    # Daily estimated costs
    hotel_per_day = 1500

    food_per_day = 700

    transport_per_day = 500

    # Budget adjustments
    if budget.lower() == "low":

        hotel_per_day = 800
        food_per_day = 400
        transport_per_day = 300

    elif budget.lower() == "comfort":

        hotel_per_day = 2000
        food_per_day = 1000
        transport_per_day = 700

    elif budget.lower() == "luxury":

        hotel_per_day = 5000
        food_per_day = 2500
        transport_per_day = 2000

    # Total estimated cost
    total_cost = (

        attraction_cost +

        (hotel_per_day * int(days)) +

        (food_per_day * int(days)) +

        (transport_per_day * int(days))

    )

    # Budget category
    if total_cost < 5000:

        budget_type = "Low Budget"

    elif total_cost < 15000:

        budget_type = "Medium Budget"

    else:

        budget_type = "Luxury"

    return {

        "total_cost": int(total_cost),

        "budget_type": budget_type

    }