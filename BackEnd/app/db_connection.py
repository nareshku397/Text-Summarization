import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional
DB_PATH = Path(__file__).resolve().parent / "summaries.db"

def init_db():
    """Create summaries table if not exists."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS summaries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            input_text TEXT NOT NULL,
            summary_text TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# def insert_summary(input_text: str, summary_text: str):
#     # """Insert one summary record."""
#     # conn = sqlite3.connect(DB_PATH)
#     # cur = conn.cursor()
#     # cur.execute(
#     #     "INSERT INTO summaries (input_text, summary_text, created_at) VALUES (?, ?, ?)",
#     #     (input_text, summary_text, datetime.utcnow().isoformat())
#     # )
#     # conn.commit()
#     # conn.close()
#     conn = sqlite3.connect(DB_PATH)
#     cur = conn.cursor()
#     cur.execute(
#         "INSERT INTO summaries (input_text, summary_text, created_at) VALUES (?, ?, ?)",
#         (input_text, summary_text, datetime.utcnow().isoformat())
#     )
#     inserted_id = cur.lastrowid
#     conn.commit()
#     conn.close()
#     return inserted_id
def insert_summary(input_text: str, summary_text: str) -> int:
    """Insert one summary record and return the inserted ID."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO summaries (input_text, summary_text, created_at) VALUES (?, ?, ?)",
            (input_text, summary_text, datetime.utcnow().isoformat())
        )
        inserted_id = cur.lastrowid
        conn.commit()
        return inserted_id
    except Exception as e:
        print(f"Error inserting summary: {e}")
        return -1  # or raise the exception
    finally:
        conn.close()

def get_all_summaries(limit: int = 10):
    """Fetch recent summaries."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT id, input_text, summary_text, created_at FROM summaries ORDER BY id DESC LIMIT ?", (limit,))
    rows = cur.fetchall()
    conn.close()
    return [
        {"id": r[0], "input_text": r[1], "summary_text": r[2], "created_at": r[3]}
        for r in rows
    ]

def get_summaries(id: str) -> List[Dict[str, Any]]:
    """Fetch recent summaries."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    
    # Fixed: Added ? placeholder and correct column selection
    cur.execute("SELECT input_text, summary_text, created_at FROM summaries WHERE id = ?", (id,))
    rows = cur.fetchall()  # Use fetchall() to get multiple records
    conn.close()
    
    return [
        {
            "input_text": row[0], 
            "summary_text": row[1], 
            "created_at": row[2]
        }
        for row in rows
    ]
