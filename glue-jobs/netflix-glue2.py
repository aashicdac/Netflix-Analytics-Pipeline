from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, explode, split

spark = SparkSession.builder.getOrCreate()

# YOUR REAL S3 PATHS
INPUT_PATH = "s3://netflix-etl-pipeline1/netflix-processed/"
OUTPUT_BASE = "s3://netflix-etl-pipeline1/netflix-curated/"

# Read processed parquet data
df = spark.read.parquet(INPUT_PATH)

# =============================
# Content type summary
# =============================
df.groupBy("type") \
  .agg(count("*").alias("count")) \
  .write.mode("overwrite") \
  .parquet(OUTPUT_BASE + "content_type_summary/")

# =============================
# Country-wise distribution
# =============================
df.groupBy("country", "type") \
  .agg(count("*").alias("count")) \
  .write.mode("overwrite") \
  .parquet(OUTPUT_BASE + "content_by_country/")

# =============================
# Rating distribution
# =============================
df.groupBy("rating", "type") \
  .agg(count("*").alias("count")) \
  .write.mode("overwrite") \
  .parquet(OUTPUT_BASE + "rating_distribution/")

# =============================
# Yearly trend (uses year_added from Job-1)
# =============================
df.groupBy("year_added", "type") \
  .agg(count("*").alias("count")) \
  .orderBy("year_added") \
  .write.mode("overwrite") \
  .parquet(OUTPUT_BASE + "yearly_content_trend/")

# =============================
# Genre distribution
# =============================
df.withColumn("genre", explode(split(col("listed_in"), ", "))) \
  .groupBy("genre") \
  .agg(count("*").alias("count")) \
  .write.mode("overwrite") \
  .parquet(OUTPUT_BASE + "genre_distribution/")