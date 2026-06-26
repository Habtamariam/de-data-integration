from abc import ABC, abstractmethod
import pandas as pd


class BaseExtractor(ABC):
    """
    Abstract base class for all data extractors.
    Every extractor must implement extract().
    """

    @abstractmethod
    def extract(self) -> pd.DataFrame:
        pass