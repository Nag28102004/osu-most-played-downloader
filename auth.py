import requests
from config import CLIENT_ID, CLIENT_SECRET

def get_token():
    response = requests.post(
        "https://osu.ppy.sh/oauth/token",
        json={
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "grant_type": "client_credentials",
            "scope": "public",
        },
    )

    response.raise_for_status()

    return response.json()["access_token"]