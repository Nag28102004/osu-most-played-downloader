# main.py
from scraper import get_maps
from downloader import download_maps

def main():
    print("Fetching your most played beatmaps...")
    most_played = get_maps()

    # Nothing to compare against locally on lazer, so just list them
    print(f"\nFound {len(most_played)} most played beatmapsets.\n")

    confirm = input(f"Open download pages for all {len(most_played)}? (y/n): ")
    if confirm.lower() == "y":
        download_maps(most_played)

if __name__ == "__main__":
    main()