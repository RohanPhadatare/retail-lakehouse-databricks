from pyspark.sql.functions import col

def test_business_events(databricks_spark):
    bronze = databricks_spark.table("retail_dev.bronze.business_events")
    silver = databricks_spark.table("retail_dev.silver.business_events")
    dedup = databricks_spark.table("retail_dev.silver.business_events_dedup")

    assert bronze.count() == 2122

    assert dedup.count() <= silver.count()

    duplicate_count = (
        dedup.groupBy("event_fingerprint").count().filter(col("count")>1).count()
    )

    assert duplicate_count == 0

    assert dedup.filter(col("event_id").isNull()).count() == 0
    assert dedup.filter(col("event_group").isNull()).count() == 0

