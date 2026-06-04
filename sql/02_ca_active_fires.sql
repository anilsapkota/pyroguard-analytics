CREATE OR REPLACE TABLE `wildfire_analytics.ca_active_fires` AS
SELECT
  latitude,
  longitude,
  bright_ti4,
  frp,
  acq_date,
  acq_time,
  confidence,
  ST_GEOGPOINT(longitude, latitude) AS fire_geog
FROM
  `wildfire_analytics.raw_active_fires`
WHERE
  confidence IN ('nominal', 'high')
  AND latitude  BETWEEN 32.5 AND 42.0
  AND longitude BETWEEN -124.5 AND -114.0;