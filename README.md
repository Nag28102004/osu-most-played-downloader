# osu! Most Played Beatmap Downloader

A small Python script that fetches your most played beatmapsets from the osu! API and downloads them via public beatmap mirrors.

## WARNING THIS ONLY WORKS ON OSU LAZER 

## What it does

1. Logs into the osu! API using your OAuth credentials
2. Fetches your full "most played" beatmapset history (with pagination, so it isn't capped at 20 results)
3. Downloads each beatmapset's `.osz` file from a mirror (no osu!supporter required)
4. Saves them to a local `downloads/` folder — drag them into your osu! client to import

## Setup

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Get your osu! API credentials

1. Go to [osu.ppy.sh/home/account/edit#oauth](https://osu.ppy.sh/home/account/edit#oauth)
2. Click "New OAuth Application"
3. Copy your Client ID and Client Secret

### 3. Configure your environment

Copy `.env.example` to a new file named `.env`:

```
cp .env.example .env
```

Then open `.env` and fill in your actual values:

```
OSU_CLIENT_ID=your_client_id_here
OSU_CLIENT_SECRET=your_client_secret_here
OSU_USER_ID=your_osu_user_id_here
SONGS_FOLDER=C:\path\to\your\osu\songs\or\export\folder
```

Your `OSU_USER_ID` is the number in your osu! profile URL, e.g. `osu.ppy.sh/users/23131661` → `23131661`.

**Never commit your real `.env` file** — it's already listed in `.gitignore` so Git won't track it.

### 4. Run it

```
python main.py
```

## Notes

- If you're on **osu!lazer**, the local "installed maps" check doesn't apply the same way stable does, since lazer stores beatmaps in a database rather than a plain folder structure. See project discussion for using [BeatmapExporter](https://github.com/kabiiQ/BeatmapExporter) to export a stable-style `Songs` folder if you want that feature.
- Downloads go through public mirrors and may occasionally miss very new, unranked, or removed beatmapsets.
- This project is not affiliated with or endorsed by osu!.
