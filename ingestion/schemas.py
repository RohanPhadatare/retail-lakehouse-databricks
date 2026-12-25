from pyspark.sql.types import *
from pyspark.sql.functions import *

orders_schema = StructType([
    StructField("subsidiary_id", StringType(), True),
    StructField("order_id", StringType(), True),
    StructField("order_timestamp", TimestampType(), True),
    StructField("customer_id", StringType(), True),
    StructField("region", StringType(), True),
    StructField("country", StringType(), True),
    StructField("city", StringType(), True),
    StructField("channel", StringType(), True),
    StructField("sku", StringType(), True),
    StructField("category", StringType(), True),
    StructField("qty", IntegerType(), True),
    StructField("unit_price", DecimalType(12,2), True),
    StructField("discount_pct", DoubleType(), True),
    StructField("coupon_code", StringType(), True),
    StructField("total_amount", DecimalType(14,2), True),
    StructField("order_date", DateType(), True)
])