from pyspark.sql import SparkSession
import pytest

@pytest.fixture(scope="session")
def spark():
  spark = (
      SparkSession.builder
      .master("local[2]")
      .appName("RetailLakehouseTests")   
      .getOrCreate()
  )

  yield spark
  
  spark.stop()