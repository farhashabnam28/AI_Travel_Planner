import pandas as pd


def recommend_places(destination, travel_type):

    # Load dataset
    data = pd.read_csv("datasets/places.csv")

    # Remove unwanted column if exists
    if "Unnamed: 0" in data.columns:
        data = data.drop(columns=["Unnamed: 0"])

    # Filter by city
    results = data[
        data["City"].str.lower() == destination.lower()
    ]

    # Convert travel type to lowercase
    travel_type = travel_type.lower()

    # Travel type mapping
    type_mapping = {

        "nature": [
            "Nature",
            "Scenic",
            "Botanical",
            "Natural Wonder"
        ],

        "historical": [
            "Historical",
            "Archaeological",
            "Architectural"
        ],

        "religious": [
            "Religious",
            "Spiritual"
        ],

        "adventure": [
            "Adventure",
            "Wildlife",
            "Trekking"
        ],

        "science": [
            "Scientific",
            "Engineering Marvel"
        ],

        "food": [
            "Food",
            "Market",
            "Shopping"
        ],

        "entertainment": [
            "Entertainment",
            "Recreational",
            "Sports"
        ]

    }

    # Apply travel type filtering
    if travel_type in type_mapping:

        keywords = type_mapping[travel_type]

        results = results[
            results["Significance"].isin(keywords)
        ]

    # If no matching travel type found
    if results.empty:

        # Reload original city results
        results = data[
            data["City"].str.lower() == destination.lower()
        ]

    # If still empty
    if results.empty:
        return []

    # Sort by ratings
    results = results.sort_values(
        by="Google review rating",
        ascending=False
    )

    # Select top 5 places
    top_places = results.head(5)

    # Return as dictionary
    return top_places.to_dict(orient="records")