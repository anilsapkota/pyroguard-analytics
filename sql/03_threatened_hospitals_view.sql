CREATE OR REPLACE VIEW `wildfire_analytics.threatened_hospitals` AS

WITH fire_buffers AS (
  SELECT
    fire_geog,
    frp,
    acq_date,
    confidence,
    ST_BUFFER(fire_geog, 80467) AS fire_zone_50mi
  FROM
    `wildfire_analytics.ca_active_fires`
)

SELECT
  h.NAME            AS hospital_name,
  h.CITY            AS hospital_city,
  h.BEDS            AS hospital_beds,
  h.TRAUMA          AS trauma_level,
  h.LATITUDE        AS hospital_lat,
  h.LONGITUDE       AS hospital_lon,
  f.acq_date        AS fire_date,
  f.frp             AS fire_intensity,
  f.confidence      AS fire_confidence,
  ROUND(ST_DISTANCE(h.hospital_geo, f.fire_geog) / 1609.34, 2) AS distance_miles
FROM
  `wildfire_analytics.ca_hospitals` h
JOIN
  fire_buffers f
ON ST_INTERSECTS(h.hospital_geo, f.fire_zone_50mi)
ORDER BY
  fire_intensity DESC,
  distance_miles ASC;