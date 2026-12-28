from pyspark.sql import DataFrame
from pyspark.sql.functions import col, row_number
from pyspark.sql.window import Window

def transform_orders(df : DataFrame) -> DataFrame :
    """
    Clean and deduplicate subsidary orders.
    """

    cleaned = (
        df.filter(col("order_id").isNotNull())
        .filter(col("customer_id").isNotNull())
        .filter(col("qty") > 0)
        .filter(col("unit_price") >= 0)
        .filter(col("total_amount") >= 0)
    )

    window = (
        Window.partitionBy("subsidiary_id", "order_id")
        .orderBy(col("ingestion_timestamp").desc())
    )

    deduplicated = (
        cleaned.withColumn("row_num", row_number().over(window))
               .filter(col("row_num") == 1)
               .drop(col("row_num"))
    )

    return deduplicated
