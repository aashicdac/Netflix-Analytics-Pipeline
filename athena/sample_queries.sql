--Top 10 Genres
SELECT genre, count
FROM netflix_db.genre_distribution
ORDER BY count DESC
LIMIT 10;
--Movies vs TV Shows
SELECT type, count
FROM netflix_db.content_type_summary;
--Top 10 Countries
SELECT country, SUM(count) AS total_titles
FROM netflix_db.content_by_country
GROUP BY country
ORDER BY total_titles DESC
LIMIT 10;
-- Rating Distribution
SELECT rating, SUM(count) AS total_titles
FROM netflix_db.rating_distribution
GROUP BY rating
ORDER BY total_titles DESC;
--Titles by Year (Trend)
SELECT year_added, SUM(count) AS total_titles
FROM netflix_db.yearly_content_trend
GROUP BY year_added
ORDER BY year_added;


