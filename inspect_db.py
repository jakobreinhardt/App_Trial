import sqlite3
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db = os.path.join(BASE_DIR, 'meals.db')

if not os.path.exists(db):
    print(f"DB not found: {db}")
    sys.exit(0)

conn = sqlite3.connect(db)
cur = conn.cursor()

print('--- Schema (sqlite_master rows) ---')
for name, typ, sql in cur.execute("SELECT name, type, sql FROM sqlite_master WHERE type IN ('table','index') ORDER BY type, name"):
    print(f"{typ}: {name}")
    if sql:
        print(sql)

print('\n--- Table data ---')
cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
for (table,) in cur.fetchall():
    print(f"\nTable: {table}")
    cols = [c[1] for c in conn.execute(f"PRAGMA table_info({table})")]
    print('Columns:', cols)
    for row in conn.execute(f"SELECT * FROM {table}"):
        print(row)

conn.close()
