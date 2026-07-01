from src.extractors.sqlserver import SQLServerExtractor
from src.transformers.pipeline_transformer import PipelineTransformer


# Test the SQL Server (core) transformation process
def test_core_transformation():

    # Load mock SQL Server sales data
    df = SQLServerExtractor(
        "data/raw/sqlserver_mock.csv"
    ).extract()

    # Create the transformer
    transformer = PipelineTransformer()

    # Transform the extracted data
    fact_df = transformer.transform_core(df)

    # Verify the expected number of valid records
    assert len(fact_df) == 4

    # Verify the expected number of rejected records
    assert len(transformer.rejects) == 2