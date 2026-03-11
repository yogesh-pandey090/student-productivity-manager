import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

# users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT UNIQUE,
password TEXT
)
""")

# tasks table (user_id add)
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
task TEXT,
priority TEXT,
status TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")