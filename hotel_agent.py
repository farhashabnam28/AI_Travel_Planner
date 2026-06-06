import pandas as pd


def recommend_hotels(destination):

    # =====================================
    # LOAD DATASET 2 (MAIN DATASET)
    # =====================================

    data2 = pd.read_csv(
        "datasets/dataset2_hotel.csv"
    )

    # Clean column names
    data2.columns = data2.columns.str.strip()

    # Convert city names to lowercase
    data2["City"] = (
        data2["City"]
        .astype(str)
        .str.lower()
    )

    # Convert destination to lowercase
    destination = destination.lower()

    # =====================================
    # SEARCH IN DATASET 2
    # =====================================

    results = data2[
        data2["City"].str.contains(
            destination,
            na=False
        )
    ]

    # =====================================
    # IF FOUND IN DATASET 2
    # =====================================

    if not results.empty:

        # Sort by hotel rating
        results = results.sort_values(
            by="Hotel_Rating",
            ascending=False
        )

        # Return top 5 hotels
        return results.head(5).to_dict(
            orient="records"
        )

    # =====================================
    # LOAD DATASET 1 AS BACKUP
    # =====================================

    data1 = pd.read_csv(
        "datasets/dataset1_hotel.csv"
    )

    # Clean columns
    data1.columns = data1.columns.str.strip()

    # Remove null ratings
    data1 = data1.dropna(
        subset=["Rating"]
    )

    # Remove duplicates
    data1 = data1.drop_duplicates()

    # Convert Place column lowercase
    data1["Place"] = (
        data1["Place"]
        .astype(str)
        .str.lower()
    )

    # =====================================
    # SEARCH DATASET 1
    # =====================================

    results = data1[
        data1["Place"].str.contains(
            destination,
            na=False
        )
    ]

    # =====================================
    # IF NO HOTELS FOUND
    # =====================================

    if results.empty:
        return []

    # =====================================
    # NORMALIZE RATING
    # 10 SCALE → 5 SCALE
    # =====================================

    results["Rating"] = (
        pd.to_numeric(
            results["Rating"],
            errors="coerce"
        ) / 2
    )

    # =====================================
    # GENERATE ESTIMATED PRICE
    # =====================================

    def generate_price(rating):

        if rating >= 4.5:
            return 5000

        elif rating >= 4:
            return 3500

        elif rating >= 3:
            return 2000

        else:
            return 1200

    results["Estimated_Price"] = (
        results["Rating"]
        .apply(generate_price)
    )

    # =====================================
    # SORT HOTELS
    # =====================================

    results = results.sort_values(
        by="Rating",
        ascending=False
    )

    # =====================================
    # RETURN TOP HOTELS
    # =====================================

    return results.head(5).to_dict(
        orient="records"
    )