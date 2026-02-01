-- Genre Distribution
CREATE EXTERNAL TABLE IF NOT EXISTS netflix_db.genre_distribution (
  genre STRING,
  count BIGINT
)
STORED AS PARQUET
LOCATION 's3://netflix-etl-pipeline1/netflix-curated/genre_distribution/';


-- Content Type Summary (Movies vs TV Shows)
CREATE EXTERNAL TABLE IF NOT EXISTS netflix_db.content_type_summary (
  type STRING,
  count BIGINT
)
STORED AS PARQUET
LOCATION 's3://netflix-etl-pipeline1/netflix-curated/content_type_summary/';


-- Content by Country
CREATE EXTERNAL TABLE IF NOT EXISTS netflix_db.content_by_country (
  country STRING,
  type STRING,
  count BIGINT
)
STORED AS PARQUET
LOCATION 's3://netflix-etl-pipeline1/netflix-curated/content_by_country/';


-- Rating Distribution
CREATE EXTERNAL TABLE IF NOT EXISTS netflix_db.rating_distribution (
  rating STRING,
  type STRING,
  count BIGINT
)
STORED AS PARQUET
LOCATION 's3://netflix-etl-pipeline1/netflix-curated/rating_distribution/';


-- Yearly Content Trend
CREATE EXTERNAL TABLE IF NOT EXISTS netflix_db.yearly_content_trend (
  year_added INT,
  type STRING,
  count BIGINT
)
STORED AS PARQUET
LOCATION 's3://netflix-etl-pipeline1/netflix-curated/yearly_content_trend/';
