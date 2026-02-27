try:
    from .base import DataSource
except ImportError:
    from base import DataSource
import pandas as pd
import requests
from io import StringIO
from requests.exceptions import RequestException

class AlphaVantageSource(DataSource):
    def __init__(self, symbol: str, api_key: str, outputsize: str = "compact"):
        self.symbol = symbol
        self.api_key = api_key
        self.outputsize = outputsize

    def fetch(self) -> pd.DataFrame:
        url = 'https://www.alphavantage.co/query'
        params = {
            "function": "TIME_SERIES_DAILY",
            "symbol": self.symbol,
            "outputsize": self.outputsize,
            "apikey": self.api_key,
            "datatype": "csv"
        }
        try:
            response = requests.get(url, params=params, timeout=30, verify=False)
            response.raise_for_status()
        except RequestException as exc:
            raise RuntimeError(f"Failed to fetch Alpha Vantage data: {exc}") from exc

        content = response.text.strip()
        if not content:
            raise RuntimeError("Alpha Vantage returned an empty response.")

        if content.startswith("{"):
            try:
                payload = response.json()
            except ValueError:
                payload = {}

            message = (
                payload.get("Error Message")
                or payload.get("Note")
                or payload.get("Information")
                or payload
            )
            raise RuntimeError(f"Alpha Vantage did not return CSV data: {message}")
        
        df = pd.read_csv(StringIO(content), parse_dates=['timestamp'])
        expected_cols = {"timestamp", "open", "high", "low", "close", "volume"}
        if not expected_cols.issubset(set(df.columns)):
            raise RuntimeError(
                "Unexpected Alpha Vantage CSV schema. "
                f"Expected columns {sorted(expected_cols)}, got {list(df.columns)}"
            )

        df.rename(columns={
            'timestamp': 'Date',
            'open': 'Open',
            'high': 'High',
            'low': 'Low',
            'close': 'Close',
            'volume': 'Volume'
        }, inplace=True)
        df.sort_values('Date', inplace=True)
        df.reset_index(drop=True, inplace=True)

        return df