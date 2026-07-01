import pandas as pd

# Import data extractors
from src.extractors.sqlserver import SQLServerExtractor
from src.extractors.postgres import PostgresExtractor

# Import transformation pipeline
from src.transformers.pipeline_transformer import PipelineTransformer

# Import loader
from src.loaders.snowflake import SnowflakeLoader


def main():

    print("Starting Pipeline...")

    # Step 1: Extract data from source files
    core_df = SQLServerExtractor(
        "data/raw/sqlserver_mock.csv"
    ).extract()

    acquired_df = PostgresExtractor(
        "data/raw/postgres_mock.csv"
    ).extract()

    # Load exchange rates
    rates_df = pd.read_csv(
        "data/raw/exchange_rates.csv"
    )

    print("Extraction completed")

    # Step 2: Transform data
    transformer = PipelineTransformer()

    # Transform SQL Server data
    core_fact = transformer.transform_core(
        core_df
    )

    # Transform PostgreSQL data
    acquired_fact = transformer.transform_acquired(
        acquired_df,
        rates_df
    )

    # Merge transformed datasets
    sales_fact = pd.concat(
        [core_fact, acquired_fact],
        ignore_index=True
    )

    # Collect rejected records
    rejects = pd.DataFrame(
        transformer.rejects
    )

    print("Transformation completed")

    # Step 3: Load processed data
    loader = SnowflakeLoader()

    # Convert Boolean values to TRUE/FALSE
    sales_fact["is_refunded"] = (
    sales_fact["is_refunded"]
    .map(lambda x: "TRUE" if x else "FALSE")
    )

    # Save Sales Fact output
    loader.save_dataframe(
        sales_fact,
        "data/processed/sales_fact.csv"
    )

    # Save rejected records
    loader.save_dataframe(
        rejects,
        "data/processed/sales_rejects.csv"
    )

    print("Pipeline finished successfully")


# Run the pipeline
if __name__ == "__main__":
    main()