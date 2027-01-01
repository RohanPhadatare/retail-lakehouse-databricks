from pyspark.sql.functions import col, sum as spark_sum
from decimal import Decimal, ROUND_HALF_UP

def normalize_currency(value):
    return Decimal(str(value)).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

def test_gold_daily_sales(databricks_spark):
    spark = databricks_spark

    silver = spark.table("retail_dev.silver.orders")
    gold = spark.table("retail_dev.gold.daily_sales")

    assert gold.agg(spark_sum("total_orders")).first()[0] == silver.count()

    silver_revenue = silver.agg(spark_sum("total_amount")).first()[0]
    gold_revenue = gold.agg(spark_sum("total_revenue")).first()[0]

    assert normalize_currency(silver_revenue) == normalize_currency(gold_revenue)


def test_gold_subsidiary_performance(databricks_spark):
    spark = databricks_spark

    gold = spark.table("retail_dev.gold.subsidiary_performance")

    assert gold.count() == 3


def test_gold_product_performance(databricks_spark):
    spark = databricks_spark

    silver = spark.table("retail_dev.silver.orders")
    gold = spark.table("retail_dev.gold.product_performance")

    silver_revenue = silver.agg(spark_sum("total_amount")).first()[0]
    gold_revenue = gold.agg(spark_sum("total_revenue")).first()[0]

    assert normalize_currency(silver_revenue) == normalize_currency(gold_revenue)


def test_gold_marketing_performance(databricks_spark):
    spark = databricks_spark

    silver = spark.table("retail_dev.silver.business_events_dedup")
    gold = spark.table("retail_dev.gold.marketing_performance")

    silver_count = silver.filter(
        col("event_group") == "marketing"
    ).count()

    gold_count = gold.agg(spark_sum("event_count")).first()[0]