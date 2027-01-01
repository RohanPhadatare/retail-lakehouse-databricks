CREATE OR REFRESH STREAMING TABLE retail_dev.bronze.business_events
COMMENT 'Raw business events ingested incrementally'
AS
SELECT 
    *,
    _metadata.file_path AS source_file,
    current_timestamp() AS ingestion_timestamp
FROM STREAM read_files(
    '/Volumes/retail_dev/bronze/raw_files/business_daily_events',
    format => 'json',
    schemaEvolutionMode => 'addNewColumns',
    rescuedDataColumn => '_rescued_data'
);


CREATE OR REFRESH STREAMING TABLE retail_dev.silver.business_events(
    CONSTRAINT valid_event_id
    EXPECT (event_id IS NOT NULL)
    ON VIOLATION DROP ROW,

    CONSTRAINT valid_timestamp
    EXPECT (timestamp IS NOT NULL)
    ON VIOLATION DROP ROW,

    CONSTRAINT valid_event_group
    EXPECT(event_group IN ('logistics','marketing','store_ops'))
    ON VIOLATION DROP ROW
)
COMMENT 'Validated business events'
AS
SELECT *
FROM STREAM retail_dev.bronze.business_events;