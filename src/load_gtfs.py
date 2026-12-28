import os
import psycopg
import csv

def load_table(table, columns):
    with open(f"data/gtfs/{table}.txt", encoding="utf-8-sig", newline="") as f:
        with conn.cursor() as cur:
            with cur.copy(f"COPY {table} ({', '.join(columns)}) FROM STDIN") as copy:
                for row in csv.DictReader(f):
                    copy.write_row([row[c] for c in columns])


conn = psycopg.connect(
    host="localhost",
    port=5432,
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    dbname=os.environ["POSTGRES_DB"],
)

conn.execute("TRUNCATE routes, stops, trips, stop_times")

load_table("routes", ["route_id", "route_short_name", "route_type"])
load_table("stops", ["stop_id", "stop_name", "stop_lat", "stop_lon"])
load_table("trips", ["trip_id", "route_id", "service_id", "trip_headsign", "direction_id"])
load_table("stop_times", ["trip_id", "stop_sequence", "stop_id", "arrival_time", "departure_time"])

conn.commit()

for table in ["routes", "stops", "trips", "stop_times"]:
    print(table, conn.execute(f"SELECT count(*) FROM {table}").fetchone()[0])

conn.close()