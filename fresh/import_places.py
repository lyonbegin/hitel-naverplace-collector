import argparse
import json
import sqlite3
from pathlib import Path

ROOT = Path.home() / "HITEL-NaverPlace-Collector"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path, help="Authorized JSON export containing place records")
    args = parser.parse_args()
    records = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("Expected a list of place records")
    ROOT.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(ROOT / "places.sqlite3") as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.executescript("""
        CREATE TABLE IF NOT EXISTS place (
            id TEXT PRIMARY KEY, name TEXT NOT NULL, category TEXT,
            address TEXT, source_url TEXT, updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS place_detail (
            place_id TEXT PRIMARY KEY REFERENCES place(id),
            payload TEXT NOT NULL, updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """)
        for record in records:
            pid = str(record["id"])
            db.execute("""INSERT INTO place(id,name,category,address,source_url)
                VALUES(?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET
                name=excluded.name,category=excluded.category,address=excluded.address,
                source_url=excluded.source_url,updated_at=CURRENT_TIMESTAMP""",
                (pid,record["name"],record.get("category"),record.get("address"),record.get("source_url")))
            if record.get("detail") is not None:
                db.execute("""INSERT INTO place_detail(place_id,payload) VALUES(?,?)
                    ON CONFLICT(place_id) DO UPDATE SET payload=excluded.payload,updated_at=CURRENT_TIMESTAMP""",
                    (pid,json.dumps(record["detail"],ensure_ascii=False)))
        print("PLACE_COUNT",db.execute("SELECT count(*) FROM place").fetchone()[0])
        print("DETAIL_COUNT",db.execute("SELECT count(*) FROM place_detail").fetchone()[0])
        print("INTEGRITY",db.execute("PRAGMA integrity_check").fetchone()[0])

if __name__ == "__main__":
    main()
