import requests
import random

# YOUR ACCESS KEY
UNSPLASH_ACCESS_KEY = "B_hpJZ9_PWXJHqqEzpScP0o_Y6T_U3039GbsQLVdAng"

# FALLBACK IMAGES
fallback_images = [

    "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",

    "https://images.unsplash.com/photo-1526772662000-3f88f10405ff",

    "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",

    "https://images.unsplash.com/photo-1470770841072-f978cf4d019e"

]


def get_place_image(place_name):

    url = "https://api.unsplash.com/search/photos"

    headers = {

        "Authorization":
        f"Client-ID {UNSPLASH_ACCESS_KEY}"

    }

    params = {

        "query": place_name,

        "per_page": 1

    }

    try:

        response = requests.get(
            url,
            headers=headers,
            params=params
        )

        print("STATUS:", response.status_code)

        # SUCCESS
        if response.status_code == 200:

            data = response.json()

            results = data.get("results")

            if results:

                return results[0]["urls"]["regular"]

        # FALLBACK
        return random.choice(fallback_images)

    except Exception as e:

        print("ERROR:", e)

        return random.choice(fallback_images)