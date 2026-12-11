from pathlib import Path
import sqlite3
from playwright.sync_api import sync_playwright

ROOT = Path.home() / "HITEL-NaverPlace-Collector"
CDP = "http://127.0.0.1:9555"

def main():
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(CDP, timeout=10000)
        print("CDP connected; contexts:", len(browser.contexts))
    ROOT.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(ROOT / "places.sqlite3") as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS place (
            id TEXT PRIMARY KEY, name TEXT NOT NULL,
            category TEXT, address TEXT, source_url TEXT,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS job (
            id INTEGER PRIMARY KEY, query TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """)
        assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    print("Fresh database ready:", ROOT / "places.sqlite3")

if __name__ == "__main__":
    main()
