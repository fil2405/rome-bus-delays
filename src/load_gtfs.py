import os
import psycopg
import csv

conn = psycopg.connect(
    host="localhost",
    port=5432,
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    dbname=os.environ["POSTGRES_DB"],
)

print(conn.execute("SELECT count(*) FROM routes").fetchone())

with open("data/gtfs/routes.txt", encoding="utf-8-sig", newline="") as f:
    with conn.cursor() as cur:
        with cur.copy("COPY routes (route_id, route_short_name, route_type) FROM STDIN") as copy:
            for row in csv.DictReader(f):
                copy.write_row((row["route_id"], row["route_short_name"], row["route_type"]))
conn.commit()

print(conn.execute("SELECT count(*) FROM routes").fetchone())
conn.close()