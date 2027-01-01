from pyspark.sql.functions import col, sha2, to_json, struct

def add_event_fingerprint(df, business_columns):

    return (
        df.withColumn(
            "event_fingerprint",
            sha2(
                to_json(
                    struct(*[col(c) for c in business_columns]),
                    {"ignoreNullFields" : "false"}
                ),
                256
            )
        )
    )
