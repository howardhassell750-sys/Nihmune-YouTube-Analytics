-- Import data/videos.csv into a SQLite table named videos first.
SELECT channel, COUNT(*) AS uploads, SUM(CAST(views AS INTEGER)) AS total_views,
       AVG(CAST(views AS REAL)) AS mean_views FROM videos GROUP BY channel;
SELECT channel,title,views FROM videos ORDER BY CAST(views AS INTEGER) DESC LIMIT 15;
SELECT channel,substr(published_at,1,7) AS month,COUNT(*) AS uploads
FROM videos GROUP BY channel,month ORDER BY month;
SELECT title, 100.0*(CAST(likes AS REAL)+CAST(comments AS REAL))/NULLIF(CAST(views AS REAL),0) AS engagement_pct
FROM videos WHERE likes IS NOT NULL AND comments IS NOT NULL ORDER BY engagement_pct DESC;
