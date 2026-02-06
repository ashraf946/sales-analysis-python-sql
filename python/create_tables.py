import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "..", "database", "sales.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

with open(os.path.join(BASE_DIR, "..", "sql", "schema.sql"), "r") as file:
    sql_script = file.read()

cursor.executescript(sql_script)

conn.commit()
conn.close()

print("✅ Tables created successfully")
