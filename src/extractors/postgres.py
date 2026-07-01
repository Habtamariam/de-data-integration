import pandas as pd
from src.extractors.base_extractor import BaseExtractor


# Extracts sales data from the PostgreSQL source
class PostgresExtractor(BaseExtractor):

    def __init__(self, file_path: str):
        # Store the CSV file path
        self.file_path = file_path

    def extract(self) -> pd.DataFrame:
        """
        Read PostgreSQL mock CSV.
        """
        # Load the CSV into a DataFrame
        return pd.read_csv(self.file_path)