import pandas as pd 
from abc import ABC, abstractmethod
class DataSource(ABC):
    """Abstract base class for data sources."""

    @abstractmethod
    def fetch(self)-> pd.DataFrame:
        """
        Must return a pandas DataFrame with columns:
        Date, Open, High, Low, Close, Volume
        """
        ...