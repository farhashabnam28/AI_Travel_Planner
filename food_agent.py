import pandas as pd


def recommend_food(destination):

    # Load restaurant dataset
    data = pd.read_csv(
        "datasets/indian_restaurants.csv",
        encoding="latin1",
        on_bad_lines="skip"
    )

    # CLEAN COLUMN NAMES
    data.columns = (
        data.columns
        .str.strip()
        .str.replace("ï»¿", "")
    )

    # Convert location to lowercase
    data["location"] = data["location"].astype(str).str.lower()

    # Convert destination to lowercase
    destination = destination.lower()

    # Smart filtering using contains
    results = data[
        data["location"].str.contains(
            destination,
            na=False
        )
    ]

    # If no results found
    if results.empty:
        return []

    # Sort by rating
    results = results.sort_values(
        by="rating",
        ascending=False
    )

    # Top 5 restaurants
    top_restaurants = results.head(5)

    # Return as dictionary
    return top_restaurants.to_dict(orient="records")