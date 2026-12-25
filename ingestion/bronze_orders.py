from pyspark.sql.functions import col, current_timestamp

from ingestion.schemas import orders_schema
from config.ingestion_config import ORDER_SOURCES

def ingest_orders(spark, source_name):
    """
    Incrementally ingest subsidiary order files into a bronze delta table.
    """
    if source_name not in ORDER_SOURCES:
        raise ValueError(f"Invalid source name: {source_name}")

    config = ORDER_SOURCES[source_name]

    reader = (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", config["format"])
        .schema(orders_schema)
    )
    options = config["options"]
    if not isinstance(options, dict):
        raise TypeError("Reader options must be a dictionary")
    
    for key, value in options.items():
        reader = reader.option(key, value)
    
    df = reader.load(config["source_path"])

    bronze_df = (
        df
        .withColumn("source_file", col("_metadata.file_path"))
        .withColumn("ingestion_timestamp", current_timestamp())
    )

    query = (
        bronze_df.writeStream
        .format("delta")
        .option("checkpointLocation", config["checkpoint_path"])
        .trigger(availableNow=True)
        .toTable(config["target_table"])
    )
    
    query.awaitTermination()

    return config["target_table"]