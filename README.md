# Rome Bus Delays

Rome's buses are often late. The city publishes live arrival predictions, but they are not always right. This project aims to measure how wrong they are, and to do better.

**Today** it loads the full official timetable of Rome's public transport (about 7.7 million stop times) into a Postgres database and checks that the data makes sense.

**Next:**

- [ ] a collector that saves the position and delay of every bus, all day
- [ ] a model that learns from that data how late a bus will be
- [ ] an API and a website to ask "when does my bus really arrive?"

## The data

The timetable is published by [Roma Mobilità](https://romamobilita.it) in GTFS, the standard format for public transport data.

| Table | One row is | Rows (Dec 2026) |
| --- | --- | --- |
| `routes` | a line | 435 |
| `stops` | a stop, with its position | 8,299 |
| `trips` | one journey of a line | 256,149 |
| `stop_times` | one trip arriving at one stop | 7,693,094 |

```mermaid
erDiagram
    routes ||--o{ trips : has
    trips ||--o{ stop_times : has
    stops ||--o{ stop_times : "is visited in"
```

Times are stored as `INTERVAL` and not as `TIME`, because in GTFS a trip that runs after midnight can have times like `25:10:00`.

## Run it

You need [Docker](https://docs.docker.com/get-docker/) and [uv](https://docs.astral.sh/uv/).

**1. Create a `.env` file** in the project folder, with your own values:

```
POSTGRES_USER=your_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=rome_bus
PGADMIN_DEFAULT_EMAIL=you@example.com
PGADMIN_DEFAULT_PASSWORD=your_password
```

**2. Download the timetable:**

```bash
mkdir -p data/gtfs
curl -L -o data/gtfs.zip https://romamobilita.it/sites/default/files/rome_static_gtfs.zip
unzip data/gtfs.zip -d data/gtfs
```

**3. Start Postgres and pgAdmin:**

```bash
docker compose up -d
```

**4. Create the tables:**

```bash
docker compose exec -T pgdb sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"' < sql/schema.sql
```

**5. Load the data** (about 3 minutes):

```bash
uv run --env-file .env python src/load_gtfs.py
```

The script empties the tables and loads them again in a single transaction. You can run it as many times as you want, and if it fails halfway the old data stays.

pgAdmin is at http://localhost:8085.

## Data checks

Run them with:

```bash
docker compose exec -T pgdb sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"' < sql/checks.sql
```

| Check | Result (Dec 2026) |
| --- | --- |
| Along a trip, time never goes backwards | 0 errors |
| Every stop is in the Rome area | 0 errors |
| Every trip has at least one stop time | 0 errors |
| No bus leaves a stop before arriving | 0 errors |
