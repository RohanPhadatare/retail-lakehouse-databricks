from pyspark.sql.functions import col


def validate_orders(df):

    checks = {
        "null_order_ids":
            df.filter(col("order_id").isNull()).count(),

        "null_timestamps":
            df.filter(col("order_timestamp").isNull()).count(),

        "duplicate_orders":
            (
                df.groupBy("subsidiary_id", "order_id")
                  .count()
                  .filter(col("count") > 1)
                  .count()
            )
    }

    failures = {
        name: count
        for name, count in checks.items()
        if count > 0
    }

    if failures:
        raise ValueError(f"Data quality validation failed: {failures}")

    return checks