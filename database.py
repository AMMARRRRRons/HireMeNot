import sqlite3

def get_connection():
    conn = sqlite3.connect("hireme.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            email TEXT,
            password TEXT,
            role TEXT,
            bio TEXT
)

    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            motivation TEXT
        )
    """)
    cursor.execute("""
    INSERT INTO users (username, email, password, role)
    VALUES ('admin', 'admin@hireme.com', 'admin123', 'admin')
    """)
    conn.commit()
    conn.close()
