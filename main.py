import pandas as pd

from src.extractors.sqlserver import SQLServerExtractor
from src.extractors.postgres import PostgresExtractor

from src.transformers.pipeline_transformer import PipelineTransformer

from src.loaders.snowflake import SnowflakeLoader


def main():

    print("Starting Pipeline...")

    # Extract
    core_df = SQLServerExtractor(
        "data/raw/sqlserver_mock.csv"
    ).extract()

    acquired_df = PostgresExtractor(
        "data/raw/postgres_mock.csv"
    ).extract()

    rates_df = pd.read_csv(
        "data/raw/exchange_rates.csv"
    )

    print("Extraction completed")

    # Transform
    transformer = PipelineTransformer()

    core_fact = transformer.transform_core(
        core_df
    )

    acquired_fact = transformer.transform_acquired(
        acquired_df,
        rates_df
    )

    sales_fact = pd.concat(
        [core_fact, acquired_fact],
        ignore_index=True
    )

    rejects = pd.DataFrame(
        transformer.rejects
    )

    print("Transformation completed")

    # Load
    loader = SnowflakeLoader()
    sales_fact["is_refunded"] = (
    sales_fact["is_refunded"]
    .map(lambda x: "TRUE" if x else "FALSE")
    )

    loader.save_dataframe(
        sales_fact,
        "data/processed/sales_fact.csv"
    )

    loader.save_dataframe(
        rejects,
        "data/processed/sales_rejects.csv"
    )

    print("Pipeline finished successfully")


if __name__ == "__main__":
    main()