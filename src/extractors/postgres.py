import pandas as pd
from src.extractors.base_extractor import BaseExtractor


class PostgresExtractor(BaseExtractor):

    def __init__(self, file_path: str):
        self.file_path = file_path

    def extract(self) -> pd.DataFrame:
        """
        Read PostgreSQL mock CSV.
        """
        return pd.read_csv(self.file_path)