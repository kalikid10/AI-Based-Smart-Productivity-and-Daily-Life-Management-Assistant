
import sqlite3
import os

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect(
    "database/productivity.db",
    check_same_thread=False
)

cursor = conn.cursor()

# TASKS
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    deadline TEXT,
    priority TEXT,
    status TEXT
)
""")

# EXPENSES
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    amount REAL,
    date TEXT
)
""")

# HABITS
cursor.execute("""
CREATE TABLE IF NOT EXISTS habits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    habit TEXT,
    progress INTEGER
)
""")

# MOODS
cursor.execute("""
CREATE TABLE IF NOT EXISTS moods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mood_text TEXT,
    sentiment TEXT
)
""")

conn.commit()
