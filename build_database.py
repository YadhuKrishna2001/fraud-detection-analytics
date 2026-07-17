"""
Loads creditcard.csv into a SQLite database (fraud.db) so exploration_queries.sql
can be run against it.
"""
import pandas as pd
import sqlite3

print("Loading creditcard.csv ...")
df = pd.read_csv('creditcard.csv')
print(f"Loaded {len(df)} rows")

conn = sqlite3.connect('fraud.db')
df.to_sql('transactions', conn, if_exists='replace', index=False)
conn.close()

print("Done — fraud.db created with a 'transactions' table.")
