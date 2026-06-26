from src.extractors.sqlserver import SQLServerExtractor
from src.extractors.postgres import PostgresExtractor


def test_sqlserver_extractor():
    """
    Verify SQL Server mock data loads successfully.
    """
    df = SQLServerExtractor(
        "data/raw/sqlserver_mock.csv"
    ).extract()

    assert len(df) > 0


def test_postgres_extractor():
    """
    Verify PostgreSQL mock data loads successfully.
    """
    df = PostgresExtractor(
        "data/raw/postgres_mock.csv"
    ).extract()

    assert len(df) > 0