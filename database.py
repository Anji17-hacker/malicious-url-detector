import sqlite3

conn = sqlite3.connect("history.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT,
    result TEXT,
    confidence REAL
)
""")

def save_scan(url, result, confidence):
    cursor.execute(
        "INSERT INTO scans (url, result, confidence) VALUES (?, ?, ?)",
        (url, result, confidence)
    )
    conn.commit()

def get_history():
    cursor.execute("SELECT * FROM scans ORDER BY id DESC LIMIT 10")
    return cursor.fetchall()
