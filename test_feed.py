import csv, io, time, zipfile
import requests
from google.transit import gtfs_realtime_pb2

BASE = "https://romamobilita.it/sites/default/files/"

def scarica(nome):
    r = requests.get(BASE + nome, timeout=120)
    r.raise_for_status()
    return r.content

def leggi_feed(nome):
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(scarica(nome))
    eta = time.time() - feed.header.timestamp
    print(f"{nome}: {len(feed.entity)} elementi, vecchio di {eta:.0f} secondi")
    return feed

with zipfile.ZipFile(io.BytesIO(scarica("rome_static_gtfs.zip"))) as z:
    with z.open("trips.txt") as f:
        corse = {r["trip_id"] for r in csv.DictReader(io.TextIOWrapper(f, "utf-8-sig"))}
print("corse nello statico:", len(corse))

for giro in range(2):
    posizioni = leggi_feed("rome_rtgtfs_vehicle_positions_feed.pb")
    ritardi = leggi_feed("rome_rtgtfs_trip_updates_feed.pb")
    if giro == 0:
        time.sleep(60)

ids = [e.trip_update.trip.trip_id for e in ritardi.entity if e.HasField("trip_update")]
trovate = sum(i in corse for i in ids)
print(f"corse realtime presenti nello statico: {trovate} su {len(ids)}")

fermate = [s for e in ritardi.entity for s in e.trip_update.stop_time_update]
con_ritardo = sum(s.arrival.HasField("delay") or s.departure.HasField("delay") for s in fermate)
con_orario = sum(s.arrival.HasField("time") or s.departure.HasField("time") for s in fermate)
print(f"fermate: {len(fermate)}, con ritardo: {con_ritardo}, con orario previsto: {con_orario}")
print(posizioni.entity[0] if posizioni.entity else "nessun veicolo")
