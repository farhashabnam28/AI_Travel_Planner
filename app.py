from flask import Flask, render_template, request

from agents.recommendation_agent import recommend_places
from agents.budget_agent import estimate_budget
from agents.weather_agent import get_weather
from agents.food_agent import recommend_food
from agents.hotel_agent import recommend_hotels
from agents.image_agent import get_place_image

app = Flask(__name__)


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def home():

    return render_template("index.html")


# =====================================
# GENERATE TRAVEL PLAN
# =====================================

@app.route("/generate", methods=["POST"])
def generate():

    # =====================================
    # GET USER INPUT
    # =====================================

    destination = request.form["destination"]

    days = request.form["days"]

    budget = request.form["budget"]

    travel_type = request.form["travel_type"]

    print(f"Destination: {destination}")
    print(f"Days: {days}")
    print(f"Budget: {budget}")
    print(f"Travel Type: {travel_type}")

    # =====================================
    # PLACE RECOMMENDATIONS
    # =====================================

    recommendations = recommend_places(
        destination,
        travel_type
    )

    # LIMIT API CALLS
    recommendations = recommendations[:3]

    # =====================================
    # ADD IMAGES TO PLACES
    # =====================================

    for place in recommendations:

        place_name = place["Name"]

        place["image_url"] = get_place_image(
            place_name + " tourist attraction india"
        )

    # =====================================
    # BUDGET ESTIMATION
    # =====================================

    budget_info = estimate_budget(
        recommendations,
        budget,
        int(days)
    )

    # =====================================
    # WEATHER INFO
    # =====================================

    weather_info = get_weather(destination)

    # =====================================
    # FOOD RECOMMENDATIONS
    # =====================================

    food_recommendations = recommend_food(
        destination
    )

    # LIMIT API CALLS
    food_recommendations = food_recommendations[:2]

    # =====================================
    # ADD IMAGES TO FOOD
    # =====================================

    for food in food_recommendations:

        # HANDLE BOTH COLUMN NAMES

        if "restaurant_name" in food:

            food_name = food["restaurant_name"]

        else:

            food_name = food["ï»¿restaurant_name"]

        food["image_url"] = get_place_image(
            destination + " restaurant food"
        )

    # =====================================
    # HOTEL RECOMMENDATIONS
    # =====================================

    hotel_recommendations = recommend_hotels(
        destination
    )

    # LIMIT API CALLS
    hotel_recommendations = hotel_recommendations[:2]

    # =====================================
    # ADD IMAGES TO HOTELS
    # =====================================

    for hotel in hotel_recommendations:

        # DATASET 2

        if "Hotel_Name" in hotel:

            hotel_name = hotel["Hotel_Name"]

        # DATASET 1

        else:

            hotel_name = hotel["Hotel Name"]

        hotel["image_url"] = get_place_image(
            destination + " luxury hotel"
        )

    # =====================================
    # RENDER RESULTS PAGE
    # =====================================

    return render_template(

        "results.html",

        destination=destination,

        days=days,

        budget=budget,

        travel_type=travel_type,

        recommendations=recommendations,

        budget_info=budget_info,

        weather_info=weather_info,

        food_recommendations=food_recommendations,

        hotel_recommendations=hotel_recommendations
    )


# =====================================
# RUN APP
# =====================================

if __name__ == "__main__":

    app.run(debug=True)