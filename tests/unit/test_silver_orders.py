from datetime import datetime

from pyspark.sql.functions import col
from pyspark.sql import SparkSession

from transformations.silver_orders import transform_orders

def test_transform_orders(spark):

    data = [
        ("BSH", "O1", "C1", 2, 100.0, 200.0, datetime(2025, 11, 1)),
        ("BSH", "O1", "C1", 2, 100.0, 200.0, datetime(2025, 11, 2)),
        ("BSH", "O2", "C2", -1, 100.0, -100.0, datetime(2025, 11, 1)),
        ("BSH", "O3", "C3", 1, 50.0, 50.0, datetime(2025, 11, 1))
    ]

    columns = [
        "subsidiary_id",
        "order_id",
        "customer_id",
        "qty",
        "unit_price",
        "total_amount",
        "ingestion_timestamp"
    ]

    df = spark.createDataFrame(data, columns)

    result = transform_orders(df)

    assert result.count() == 2

    ids = [row.order_id for row in result.select("order_id").collect()]

    assert set(ids) == {"O1", "O3"}
