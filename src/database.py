import sqlite3

DB_NAME = "data/business_automation.db"

def create_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS activity_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        module_name TEXT,
        user_input TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def add_activity(module_name, user_input):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO activity_logs (module_name, user_input)
    VALUES (?, ?)
    """, (module_name, user_input))

    conn.commit()
    conn.close()