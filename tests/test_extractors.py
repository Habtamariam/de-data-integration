from src.extractors.sqlserver import SQLServerExtractor
from src.extractors.postgres import PostgresExtractor


# Test SQL Server extractor
def test_sqlserver_extractor():
    """
    Verify SQL Server mock data loads successfully.
    """
    # Extract data from the SQL Server mock CSV
    df = SQLServerExtractor(
        "data/raw/sqlserver_mock.csv"
    ).extract()

    # Ensure the extracted data is not empty
    assert len(df) > 0


# Test PostgreSQL extractor
def test_postgres_extractor():
    """
    Verify PostgreSQL mock data loads successfully.
    """
    # Extract data from the PostgreSQL mock CSV
    df = PostgresExtractor(
        "data/raw/postgres_mock.csv"
    ).extract()

    # Ensure the extracted data is not empty
    assert len(df) > 0