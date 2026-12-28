CREATE OR REFRESH STREAMING TABLE retail_dev.bronze.customer_changes
COMMENT 'Raw customer CDC events from subsidiary systems'
AS
SELECT 
    customer_id,
    first_name,
    last_name,
    email,
    city,
    signup_date,
    source_subsidiary,
    loyalty_tier,
    operation,
    CAST(timestamp AS Timestamp) as event_timestamp,
    _metadata.file_path as source_file,
    current_timestamp() as ingestion_timestamp
FROM STREAM read_files(
    '/Volumes/retail_dev/bronze/raw_files/customer_changes_daily',
    format => 'json'
);


CREATE OR REFRESH STREAMING TABLE retail_dev.silver.customers_scd1;

CREATE FLOW customers_scd1_flow AS
AUTO CDC INTO retail_dev.silver.customers_scd1
FROM STREAM(retail_dev.bronze.customer_changes)
KEYS (customer_id)
APPLY AS DELETE WHEN operation = 'deleted'
SEQUENCE BY (event_timestamp)
COLUMNS * EXCEPT(
    operation,
    event_timestamp,
    source_file,
    ingestion_timestamp
)
STORED AS SCD TYPE 1;


CREATE OR REFRESH STREAMING TABLE retail_dev.silver.customers_scd2;

CREATE FLOW customers_scd2_flow AS
AUTO CDC INTO retail_dev.silver.customers_scd2
FROM STREAM(retail_dev.bronze.customer_changes)
KEYS (customer_id)
APPLY AS DELETE WHEN operation = 'deleted'
SEQUENCE BY (event_timestamp)
COLUMNS * EXCEPT(
    operation,
    event_timestamp,
    source_file,
    ingestion_timestamp
)
STORED AS SCD TYPE 2;