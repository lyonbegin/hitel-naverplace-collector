from pathlib import Path
import sqlite3

root = Path.home() / "HITEL-NaverPlace-mac" / "database-v1"
root.mkdir(parents=True, exist_ok=True)
db = root / "naverplace.sqlite3"
with sqlite3.connect(db) as conn:
    conn.execute("PRAGMA foreign_keys=ON")
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS place (
        place_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT,
        address TEXT,
        source_url TEXT,
        updated_at TEXT DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS import_job (
        job_id INTEGER PRIMARY KEY,
        source TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'PENDING',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    );
    """)
    result = conn.execute("PRAGMA integrity_check").fetchone()[0]
    if result != "ok":
        raise RuntimeError(result)
print(f"Database ready: {db}")
