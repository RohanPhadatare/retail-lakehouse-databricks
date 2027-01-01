from pyspark import pipelines as dp
from pyspark.sql.functions import col, sha2, to_json, struct

business_columns = [
    "event_id",
    "timestamp",
    "event_group",
    "event_type",
    "subsidiary_id",
    "warehouse_id",
    "carrier",
    "batch_id",
    "num_packages",
    "destination_region",
    "campaign_id",
    "channel",
    "impressions",
    "clicks",
    "conversions",
    "spend_usd",
    "store_id",
    "region",
    "city",
    "opened_by_employee_id"
]

@dp.table(
    name = "business_events_dedup",
    comment = "Business events deduplicated using business attributes"
)
def business_events_dedup():

    df = spark.readStream.table('retail_dev.silver.business_events')

    fingerprinted = df.withColumn(
        "event_fingerprint", 
        sha2(
            to_json(
                struct(
                    *[col(c) for c in business_columns]
                    ),
                {"ignoreNullFields" : "false"}
                ),
            256
        )
    )

    return fingerprinted.dropDuplicates(["event_fingerprint"])