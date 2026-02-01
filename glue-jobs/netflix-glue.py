from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, regexp_extract, to_date, year

spark = SparkSession.builder.getOrCreate()

# YOUR REAL S3 PATHS
INPUT_PATH = "s3://netflix-etl-pipeline1/netflix-raw/"
OUTPUT_PATH = "s3://netflix-etl-pipeline1/netflix-processed/"

# Read raw CSV data
df = spark.read.option("header", "true").csv(INPUT_PATH)

# Trim all string columns
for c in df.columns:
    df = df.withColumn(c, trim(col(c)))

# Convert date_added to date format
df = df.withColumn("date_added", to_date(col("date_added"), "MMMM d, yyyy"))

# Remove invalid countries
df = df.filter(
    (col("country").isNotNull()) &
    (col("country") != "") &
    (col("country") != "Not Given")
)

# Drop director column safely
if "director" in df.columns:
    df = df.drop("director")

# Extract numeric duration
df = df.withColumn(
    "duration_value",
    regexp_extract(col("duration"), "(\\d+)", 1).cast("int")
)

# Feature engineering: extract year from date_added
df = df.withColumn("year_added", year(col("date_added")))

# Remove duplicate records
df = df.dropDuplicates()

# Write processed data as parquet
df.write.mode("overwrite").parquet(OUTPUT_PATH)

