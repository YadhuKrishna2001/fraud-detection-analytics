"""
Runs exploration_queries.sql against fraud.db and prints the results
directly in the terminal — no separate SQL tool needed.
"""
import sqlite3

conn = sqlite3.connect('fraud.db')
cur = conn.cursor()

raw = open('exploration_queries.sql').read()
lines = [l for l in raw.split('\n') if not l.strip().startswith('--')]
clean = '\n'.join(lines)
queries = [q.strip() for q in clean.split(';') if q.strip()]

for i, q in enumerate(queries, 1):
    print(f"\n=== Query {i} ===")
    cur.execute(q)
    cols = [d[0] for d in cur.description]
    print(" | ".join(cols))
    for row in cur.fetchall():
        print(row)

conn.close()
print("\nDone.")
