-- Phase 1 schema: a single flat albums table.
-- This intentionally skips normalization (separate artists/genres tables) —
-- that comes in Phase 2. Right now the goal is proving the pipeline works.

CREATE TABLE IF NOT EXISTS albums (
    id SERIAL PRIMARY KEY,
    deezer_id BIGINT UNIQUE NOT NULL,   -- Deezer's own ID; prevents duplicate imports
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    genre TEXT,
    release_year INT,
    cover_url TEXT,
    rarity TEXT DEFAULT 'Common',
    value INT DEFAULT 100,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Index for the /albums/{id} and /search lookups we'll build on top of this
CREATE INDEX IF NOT EXISTS idx_albums_title ON albums (title);
