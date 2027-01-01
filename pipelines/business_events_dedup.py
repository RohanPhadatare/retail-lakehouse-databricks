from pyspark import pipelines as dp
from pyspark.sql.functions import col, sha2, to_json, struct
from transformations.business_events import add_event_fingerprint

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
    name = "retail_dev.silver.business_events_dedup",
    comment = "Business events deduplicated using business attributes"
)
def business_events_dedup():

    df = spark.readStream.table('retail_dev.silver.business_events')

    fingerprinted = add_event_fingerprint(df, business_columns)

    return fingerprinted.dropDuplicates(["event_fingerprint"])