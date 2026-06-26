import pandas as pd

from src.extractors.postgres import PostgresExtractor
from src.transformers.pipeline_transformer import PipelineTransformer


def test_acquired_transformation():

    sales_df = PostgresExtractor(
        "data/raw/postgres_mock.csv"
    ).extract()

    rates_df = pd.read_csv(
    "data/raw/exchange_rates.csv",
    sep=","
    )
    transformer = PipelineTransformer()

    fact_df = transformer.transform_acquired(
        sales_df,
        rates_df
    )

    assert len(fact_df) == 3
    assert len(transformer.rejects) == 2