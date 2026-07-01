# tests/test_loader.py

import pandas as pd

from src.loaders.snowflake import SnowflakeLoader


def test_loader():

    # Create sample test data
    df = pd.DataFrame(
        {"id": [1, 2]}
    )

    # Create the loader object
    loader = SnowflakeLoader()

    # Save the data to a CSV file
    loader.save_dataframe(
        df,
        "data/processed/test_output.csv"
    )

    # Test passes if no exception occurs
    assert True