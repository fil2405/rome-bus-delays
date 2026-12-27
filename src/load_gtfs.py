import os
import psycopg

conn = psycopg.connect(
    host="localhost",
    port=5432,
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    dbname=os.environ["POSTGRES_DB"],
)

print(conn.execute("SELECT count(*) FROM routes").fetchone())
conn.close()