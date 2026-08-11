
"""
Database Integration using Raw SQL
"""
from fastapi import FastAPI
import sqlite3

app = FastAPI()
# ------------------------------------------
# Step 1: Connect to SQLite Database
# ------------------------------------------
# If test.db doesn't exist, SQLite creates it automatically.
import sqlite3
conn = sqlite3.connect(
    "RawSQL.db",
    check_same_thread=False
)

# ------------------------------------------
# Step 2: Create a Cursor
# ------------------------------------------
# Cursor is used to execute SQL queries.
cursor = conn.cursor()

# ------------------------------------------
# Step 3: Create Table (only if it doesn't exist)
# ------------------------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS todos(
    id INTEGER PRIMARY KEY,
    title TEXT,
    completed BOOLEAN
)
""")

# ------------------------------------------
# Step 4: Save Changes
# ------------------------------------------
conn.commit()

# ------------------------------------------
# Step 4: Use Database in FastAPI
# ------------------------------------------
@app.get("/tables")
def get_tables():

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table';"
    )

    tables = cursor.fetchall()

    return {
        "tables": tables
    }
