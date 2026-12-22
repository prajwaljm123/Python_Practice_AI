import sqlite3

conn = sqlite3.connect("testdb")

cursor=conn.cursor()

print("Database is Ready")