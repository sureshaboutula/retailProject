import pytest
from lib.Utils import get_spark_session

# @pytest.fixture
# def spark():
#     return get_spark_session("LOCAL")

@pytest.fixture
def spark():
    "Create Spark Session"
    spark_session = get_spark_session("LOCAL")
    yield spark_session
    spark_session.stop()

@pytest.fixture
def expected_results(spark):
    "gives expected results for count_orders_state test"
    results_schema = "state string,count int"
    return spark.read \
        .format("csv") \
        .schema(results_schema) \
        .load("data/test_result/state_aggregate.csv")