import requests
import time
from pathlib import Path

MIRRORS = [
    "https://api.nerinyan.moe/d/{id}",
    "https://catboy.best/d/{id}",
    "https://beatconnect.io/b/{id}",
]

def try_download(beatmap_id, filepath):
    for mirror in MIRRORS:
        url = mirror.format(id=beatmap_id)
        try:
            response = requests.get(url, timeout=30, allow_redirects=True)
            if response.status_code == 200 and len(response.content) > 1000:
                with open(filepath, "wb") as f:
                    f.write(response.content)
                return mirror  # which mirror worked
        except requests.RequestException:
            continue
    return None

def download_maps(maps, download_folder="downloads"):
    Path(download_folder).mkdir(exist_ok=True)
    total = len(maps)

    print()
    for i, beatmap in enumerate(maps, start=1):
        print(f"[{i}/{total}] {beatmap['artist']} - {beatmap['title']}")

        filepath = f"{download_folder}/{beatmap['id']}.osz"
        used_mirror = try_download(beatmap["id"], filepath)

        if used_mirror:
            print(f"    Saved via {used_mirror.split('/')[2]}")
        else:
            print(f"    Failed on all mirrors — beatmapset {beatmap['id']} may be missing/unranked/removed")

        time.sleep(1)

    print("\nFinished! Drag the .osz files into your lazer window to import them.")