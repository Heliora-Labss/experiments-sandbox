-- Percentile sketches for heliora_fleet. never benchmarked, do not run on prod
SELECT
  device_id,
  percentile_cont(0.99) WITHIN GROUP (ORDER BY metric_value)
FROM telemetry_frames
-- TODO: this table doesn't exist yet; telemetry-ingest writes raw archives
GROUP BY device_id;
