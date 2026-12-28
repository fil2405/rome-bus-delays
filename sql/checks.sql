-- Count pairs of consecutive stops, to be sure the next check skips nothing.
-- Expected: rows in stop_times - rows in trips
SELECT COUNT(*) AS Counter
FROM stop_times AS s1
JOIN stop_times AS s2 ON s1.trip_id = s2.trip_id AND s1.stop_sequence - 1 = s2.stop_sequence;


-- Check if prev arrival_time is greater than current arrival_time. Expected: 0
SELECT s1.stop_sequence AS Fermata, s1.arrival_time AS Arrivo, s2.stop_sequence AS Fermata_Precedente, s2.arrival_time AS Arrivo_Precedente
FROM stop_times AS s1
JOIN stop_times AS s2 ON s1.trip_id = s2.trip_id AND s1.stop_sequence - 1 = s2.stop_sequence
WHERE s2.arrival_time > s1.arrival_time
ORDER BY s1.stop_sequence;