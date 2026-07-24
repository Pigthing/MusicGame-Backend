"""
Phase 1 backend API.

Run locally:
    uvicorn main:app --reload

Then visit http://localhost:8000/docs for interactive testing.
"""

import os
from fastapi import FastAPI, HTTPException
import psycopg2
import psycopg2.extras

app = FastAPI(title="MusicGame API - Phase 1")

# Reads DATABASE_URL from the environment (Render provides this automatically
# once you link the Postgres instance to the web service). Falls back to
# local defaults so `uvicorn main:app --reload` still works on your machine
# without setting anything.
DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "dbname=musicgame user=postgres password=password123 host=localhost port=5432",
)


def get_connection():
    return psycopg2.connect(DATABASE_URL, cursor_factory=psycopg2.extras.RealDictCursor)


@app.get("/")
def root():
    return {"status": "ok", "service": "musicgame-api", "phase": 1}


@app.get("/albums/{album_id}")
def get_album(album_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM albums WHERE id = %s", (album_id,))
    album = cur.fetchone()
    cur.close()
    conn.close()

    if not album:
        raise HTTPException(status_code=404, detail="Album not found")

    return album


@app.get("/albums")
def list_albums(limit: int = 20):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM albums ORDER BY id LIMIT %s", (limit,))
    albums = cur.fetchall()
    cur.close()
    conn.close()
    return albums

from services.image_service import convert_cover_to_pixels

@app.get("/album-cover/{album_id}")
def get_album_cover(album_id: int):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT cover_url FROM albums WHERE id = %s",
        (album_id,)
    )

    album = cur.fetchone()

    cur.close()
    conn.close()


    if not album:
        raise HTTPException(
            status_code=404,
            detail="Album not found"
        )


    return convert_cover_to_pixels(
        album["cover_url"]
    )
