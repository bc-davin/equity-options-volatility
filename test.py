import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
from data_ingestion import massive 

def test_massive_data_source():
    api_key = "PzAUT2FEVjKaxra1Qior186gSeR776tc"
    data_source = massive.MassiveDataSource(api_key=api_key, request_delay=0.5, verify=False)
    ticker = "AAPL"
    spot_price = data_source.fetch_spot_price(ticker)
    print(f"Spot price for {ticker}: {spot_price}")
    expirations = data_source.fetch_available_expirations(ticker)
    print(f"Available expirations for {ticker}: {expirations}")


if __name__ == "__main__":
    test_massive_data_source()