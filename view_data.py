import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.execute("SELECT * FROM tasks")

for row in cursor:
    print(row)

conn.close()