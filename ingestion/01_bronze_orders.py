from pyspark.sql.functions import (current_timestamp, input_file_name, col)

from pyspark.sql.types import (StructType, StructField, StringType, IntegerType, DoubleType, TimestampType, DateType)

landing_path = "/Volumes/retail_dev/bronze/raw_files/bright_home_orders"

checkpoint_path = "/Volumes/retail_dev/bronze/checkpoints/bright_home_orders"

target_table = "retail_dev.bronze.bright_home_orders"

schema = StructType([
    StructField("subsidiary_id", StringType()),
    StructField("order_id", StringType()),
    StructField("order_timestamp", TimestampType()),
    StructField("customer_id", StringType()),
    StructField("region", StringType()),
    StructField("country", StringType()),
    StructField("city", StringType()),
    StructField("channel", StringType()),
    StructField("sku", StringType()),
    StructField("category", StringType()),
    StructField("qty", IntegerType()),
    StructField("unit_price", DoubleType()),
    StructField("discount_pct", DoubleType()),
    StructField("coupon_code", StringType()),
    StructField("total_amount", DoubleType()),
    StructField("order_date", DateType())
])

df = (
    spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format","csv")
    .option("header","true")
    .schema(schema)
    .load(landing_path)
)

bronze_df = (
    df.withColumn("source_file",col("_metadata.file_path"))
    .withColumn("ingestion_timestamp", current_timestamp())
)

query = (
    bronze_df.writeStream
    .format("delta")
    .option("checkpointLocation",checkpoint_path)
    .trigger(availableNow=True)
    .toTable(target_table)
)

query.awaitTermination()