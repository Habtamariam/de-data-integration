from abc import ABC, abstractmethod
import pandas as pd


# Base class for all data extractors
class BaseExtractor(ABC):
    """
    Abstract base class for all data extractors.
    Every extractor must implement extract().
    """

    @abstractmethod
    def extract(self) -> pd.DataFrame:
        # Read data and return it as a Pandas DataFrame
        pass