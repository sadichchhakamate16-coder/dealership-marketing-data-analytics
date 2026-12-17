-- Import the Data sheet as table leads (columns renamed with underscores). SQLite syntax.
-- 1. Funnel by source
SELECT lead_source, COUNT(*) AS enquiries, SUM(test_drive) AS test_drives,
       SUM(booked) AS bookings, SUM(delivered) AS deliveries,
       ROUND(100.0*SUM(delivered)/COUNT(*),1) AS conversion_pct
FROM leads GROUP BY lead_source ORDER BY conversion_pct DESC;

-- 2. First-touch vs last-touch sales
SELECT source, SUM(first_t) AS first_touch, SUM(last_t) AS last_touch FROM (
  SELECT first_touch_source AS source, 1 AS first_t, 0 AS last_t FROM leads WHERE delivered=1
  UNION ALL
  SELECT lead_source, 0, 1 FROM leads WHERE delivered=1
) GROUP BY source;

-- 3. Monthly cohort (dates stored as YYYY-MM-DD)
SELECT strftime('%Y-%m', date) AS cohort, COUNT(*) AS enquiries,
       SUM(CASE WHEN delivered=1 AND julianday(delivery_date)-julianday(date)<=30 THEN 1 ELSE 0 END) AS in_30_days
FROM leads GROUP BY cohort ORDER BY cohort;
