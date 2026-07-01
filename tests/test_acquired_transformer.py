import pandas as pd

from src.extractors.postgres import PostgresExtractor
from src.transformers.pipeline_transformer import PipelineTransformer


# Test the PostgreSQL data transformation
def test_acquired_transformation():

    # Load PostgreSQL mock sales data
    sales_df = PostgresExtractor(
        "data/raw/postgres_mock.csv"
    ).extract()

    # Load exchange rates
    rates_df = pd.read_csv(
        "data/raw/exchange_rates.csv",
        sep=","
    )

    # Create transformer
    transformer = PipelineTransformer()

    # Transform acquired sales data
    fact_df = transformer.transform_acquired(
        sales_df,
        rates_df
    )

    # Verify expected valid and rejected records
    assert len(fact_df) == 3
    assert len(transformer.rejects) == 2