import asyncio, json, sqlite3
from pathlib import Path
from typing import List, Dict
from datetime import datetime

MEM_DIR = Path("src/data/memory")
MEM_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = MEM_DIR / "memories.sqlite"

def _init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""CREATE TABLE IF NOT EXISTS sessions(session_id TEXT PRIMARY KEY,last_update TEXT,data TEXT)""")
    conn.commit(); conn.close()

if not DB_PATH.exists(): _init_db()

class MemoryHub:
    @staticmethod
    def save(session_id: str, msgs: List[Dict]):
        conn = sqlite3.connect(DB_PATH)
        key = f"short_{session_id}"
        conn.execute("INSERT OR REPLACE INTO sessions VALUES (?,?,?)",(key,datetime.utcnow().isoformat(),json.dumps(msgs[-15:])))
        conn.commit(); conn.close()

    @staticmethod
    def load(session_id: str) -> List[Dict]:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.execute("SELECT data FROM sessions WHERE session_id=?", (f"short_{session_id}",))
        row = cur.fetchone(); conn.close()
        return json.loads(row[0]) if row else []

    @staticmethod
    def reset():
        if DB_PATH.exists(): DB_PATH.unlink()
