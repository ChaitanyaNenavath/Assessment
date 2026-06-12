import sqlite3

conn = sqlite3.connect(
    "calls.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS calls(
id INTEGER PRIMARY KEY AUTOINCREMENT,
mc_number TEXT,
load_id TEXT,
outcome TEXT,
sentiment TEXT,
final_rate REAL
)
""")

conn.commit()