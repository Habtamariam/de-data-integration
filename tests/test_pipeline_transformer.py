from src.extractors.sqlserver import SQLServerExtractor
from src.transformers.pipeline_transformer import PipelineTransformer


def test_core_transformation():

    df = SQLServerExtractor(
        "data/raw/sqlserver_mock.csv"
    ).extract()

    transformer = PipelineTransformer()

    fact_df = transformer.transform_core(df)

    assert len(fact_df) == 4

    assert len(transformer.rejects) == 2