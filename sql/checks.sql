-- Count pairs of consecutive stops, to be sure the next check skips nothing.
-- Expected: rows in stop_times - rows in trips
SELECT COUNT(*) AS stop_pairs
FROM stop_times AS s1
JOIN stop_times AS s2 ON s1.trip_id = s2.trip_id AND s1.stop_sequence - 1 = s2.stop_sequence;

-- Check if prev arrival_time is greater than current arrival_time. Expected: no rows
SELECT s1.trip_id, s1.stop_sequence AS stop, s1.arrival_time AS arrival, s2.stop_sequence AS prev_stop, s2.arrival_time AS prev_arrival
FROM stop_times AS s1
JOIN stop_times AS s2 ON s1.trip_id = s2.trip_id AND s1.stop_sequence - 1 = s2.stop_sequence
WHERE s2.arrival_time > s1.arrival_time
ORDER BY s1.stop_sequence;

-- Check that all stops are in the Rome area (about 20 km of margin). Expected: no rows
SELECT stop_id, stop_name, stop_lat, stop_lon
FROM stops
WHERE stop_lat < 41.5
   OR stop_lat > 42.3
   OR stop_lon < 12.0
   OR stop_lon > 13.0;

-- Check that every trip has at least one stop time. Expected: 0
SELECT COUNT(*) AS trips_without_times
FROM trips
LEFT JOIN stop_times ON stop_times.trip_id = trips.trip_id
WHERE stop_times.stop_sequence IS NULL;

-- Check that no bus leaves a stop before arriving. Expected: 0
SELECT COUNT(*) AS early_departures
FROM stop_times
WHERE departure_time < arrival_time;
