import requests
from auth import get_token
from config import USER_ID

def get_maps():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    maps = []
    offset = 0
    limit = 50  # max the API allows per page

    while True:
        response = requests.get(
            f"https://osu.ppy.sh/api/v2/users/{USER_ID}/beatmapsets/most_played",
            headers=headers,
            params={"limit": limit, "offset": offset}
        )

        response.raise_for_status()
        data = response.json()

        if not data:
            break

        for beatmap in data:
            maps.append({
                "id": beatmap["beatmapset"]["id"],
                "artist": beatmap["beatmapset"]["artist"],
                "title": beatmap["beatmapset"]["title"],
                "plays": beatmap["count"]
            })

        offset += limit

        # if the API returned fewer than a full page, we've reached the end
        if len(data) < limit:
            break

    return maps