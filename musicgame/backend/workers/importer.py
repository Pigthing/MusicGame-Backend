"""
Phase 1 Deezer importer.

Fetches a single album from Deezer's public API and inserts it into
the albums table. Deezer's basic album/artist endpoints require no
API key, which is why this script has no auth logic.

Usage:
    python importer.py 302127
    python importer.py 302127 3145758 5980878   # multiple IDs at once
"""

import sys
import requests
import psycopg2

DB_CONFIG = {
    "dbname": "musicgame",
    "user": "postgres",
    "password": "password123",
    "host": "localhost",
    "port": 5432,
}


def fetch_album_from_deezer(deezer_album_id: int) -> dict:
    url = f"https://api.deezer.com/album/{deezer_album_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    if "error" in data:
        raise ValueError(f"Deezer returned an error for ID {deezer_album_id}: {data['error']}")
    return data


def insert_album(data: dict) -> None:
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    genre = None
    if data.get("genres") and data["genres"].get("data"):
        genre = data["genres"]["data"][0]["name"]

    release_year = None
    if data.get("release_date"):
        release_year = int(data["release_date"][:4])

    cur.execute(
        """
        INSERT INTO albums (deezer_id, title, artist, genre, release_year, cover_url)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (deezer_id) DO UPDATE SET
            title = EXCLUDED.title,
            artist = EXCLUDED.artist,
            genre = EXCLUDED.genre,
            release_year = EXCLUDED.release_year,
            cover_url = EXCLUDED.cover_url
        RETURNING id
        """,
        (
            data["id"],
            data["title"],
            data["artist"]["name"],
            genre,
            release_year,
            data.get("cover_big") or data.get("cover_medium"),
        ),
    )
    row_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    print(f"[OK] id={row_id} deezer_id={data['id']} '{data['title']}' by {data['artist']['name']}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python importer.py <deezer_album_id> [more ids...]")
        print("Example: python importer.py 302127   (The Black Parade - MCR)")
        sys.exit(1)

    for raw_id in sys.argv[1:]:
        try:
            album_data = fetch_album_from_deezer(int(raw_id))
            insert_album(album_data)
        except Exception as e:
            print(f"[FAIL] deezer_id={raw_id}: {e}")


if __name__ == "__main__":
    main()
