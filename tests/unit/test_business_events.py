from pyspark.sql.functions import col
from transformations.business_events import add_event_fingerprint

def test_add_event_fingerprint(spark):

    data = [
        ("evt_101", "logistics", "BSH"),
        ("evt_101", "logistics", "BSH"),
        ("evt_101", "marketing", "BSH")
    ]

    df = spark.createDataFrame(
        data,
        ["event_id", "event_group", "subsidiary_id"]
    )

    result = add_event_fingerprint(
        df,
        ["event_id", "event_group", "subsidiary_id"]
    )

    hashes = [
        row.event_fingerprint
        for row in result.collect()
    ]

    assert hashes[0] == hashes[1]
    assert hashes[0] != hashes[2]