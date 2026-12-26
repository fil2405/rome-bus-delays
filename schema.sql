CREATE TABLE routes (
    route_id         TEXT PRIMARY KEY,
    route_short_name TEXT,
    route_type       INTEGER
);

CREATE TABLE stops (
    stop_id         TEXT PRIMARY KEY,
    stop_name       TEXT,
    stop_lat        DOUBLE PRECISION,
    stop_lon        DOUBLE PRECISION
);

CREATE TABLE trips(
    trip_id         TEXT PRIMARY KEY,
    route_id        TEXT REFERENCES routes (route_id),
    service_id      TEXT,
    trip_headsign   TEXT,
    direction_id    INTEGER
);

CREATE TABLE stop_times(
    trip_id         TEXT REFERENCES trips (trip_id),
    stop_sequence   INTEGER,
    stop_id         TEXT REFERENCES stops (stop_id),
    arrival_time    INTERVAL,
    departure_time  INTERVAL,

    PRIMARY KEY(trip_id, stop_sequence)
);