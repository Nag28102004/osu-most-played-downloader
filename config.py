import os
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("OSU_CLIENT_ID")
CLIENT_SECRET = os.getenv("OSU_CLIENT_SECRET")
USER_ID = os.getenv("OSU_USER_ID")
SONGS_FOLDER = os.getenv("SONGS_FOLDER")