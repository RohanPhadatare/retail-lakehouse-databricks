from pyspark.sql.functions import col

def test_bronze_orders(databricks_spark):

    expected_counts = {
        "bright_home_orders" : 1158,
        "lumina_sports_orders" : 1097,
        "northstar_outfitters_orders" : 986
    }

    for table, expected in expected_counts.items():
        
        df = databricks_spark.table(f"retail_dev.bronze.{table}")

        actual_count = df.count()

        assert actual_count == expected, f"Expected {expected} got {actual_count}"

        assert df.filter(col("order_id").isNull()).count() == 0

        assert df.filter(col("order_timestamp").isNull()).count() == 0

        assert df.filter(col("total_amount").isNull()).count() == 0

        print(f"Passed {table}")