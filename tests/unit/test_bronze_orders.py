import pytest

from config.ingestion_config import ORDER_SOURCES
from ingestion.schemas import orders_schema
from ingestion.bronze_orders import ingest_orders

def test_source_configurations():
    required_keys = {
        "format",
        "source_path",
        "target_table",
        "checkpoint_path",
        "options"
    }

    for source_name, config in ORDER_SOURCES.items():
        assert set(required_keys).issubset(set(config.keys()))
        

def test_supported_formats():
    supported_formats = ["json", "csv"]

    for config in ORDER_SOURCES.values():
        assert config["format"] in supported_formats


def test_schema_columns():
    expected_columns = {
        "subsidiary_id",
        "order_id",
        "customer_id",
        "qty",
        "unit_price",
        "total_amount",
        "order_date"
    }

    actual_columns = set(orders_schema.fieldNames())

    assert expected_columns.issubset(actual_columns)


def test_invalid_source():
    with pytest.raises(ValueError):
        ingest_orders(None, "invalid_source")