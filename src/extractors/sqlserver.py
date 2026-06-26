import pandas as pd
from src.extractors.base_extractor import BaseExtractor


class SQLServerExtractor(BaseExtractor):

    def __init__(self, file_path: str):
        self.file_path = file_path

    def extract(self) -> pd.DataFrame:
        """
        Read SQL Server mock CSV.
        """
        return pd.read_csv(self.file_path)