import pytest
from pyspark.sql import SparkSession

@pytest.fixture(scope = "session")
def databricks_spark():
    spark = SparkSession.getActiveSession()

    if spark is None:
        pytest.fail('Active databricks spark session is required')

    return spark