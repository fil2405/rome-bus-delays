import csv, io, time, zipfile
import requests
from google.transit import gtfs_realtime_pb2

BASE = "https://romamobilita.it/sites/default/files/"

def download(name):
    r = requests.get(BASE + name, timeout=120)
    r.raise_for_status()
    return r.content

def read_feed(name):
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(download(name))
    age = time.time() - feed.header.timestamp
    print(f"{name}: {len(feed.entity)} entities, {age:.0f} seconds old")
    return feed

with zipfile.ZipFile(io.BytesIO(download("rome_static_gtfs.zip"))) as z:
    with z.open("trips.txt") as f:
        trips = {r["trip_id"] for r in csv.DictReader(io.TextIOWrapper(f, "utf-8-sig"))}
print("trips in the timetable:", len(trips))

for attempt in range(2):
    positions = read_feed("rome_rtgtfs_vehicle_positions_feed.pb")
    updates = read_feed("rome_rtgtfs_trip_updates_feed.pb")
    if attempt == 0:
        time.sleep(60)

ids = [e.trip_update.trip.trip_id for e in updates.entity if e.HasField("trip_update")]
found = sum(i in trips for i in ids)
print(f"realtime trips found in the timetable: {found} of {len(ids)}")

stops = [s for e in updates.entity for s in e.trip_update.stop_time_update]
with_delay = sum(s.arrival.HasField("delay") or s.departure.HasField("delay") for s in stops)
with_time = sum(s.arrival.HasField("time") or s.departure.HasField("time") for s in stops)
print(f"stops: {len(stops)}, with delay: {with_delay}, with predicted time: {with_time}")
print(positions.entity[0] if positions.entity else "no vehicles")
