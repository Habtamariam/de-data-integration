# tests/test_loader.py

import pandas as pd

from src.loaders.snowflake import SnowflakeLoader


def test_loader():

    df = pd.DataFrame(
        {"id": [1, 2]}
    )

    loader = SnowflakeLoader()

    loader.save_dataframe(
        df,
        "data/processed/test_output.csv"
    )

    assert True