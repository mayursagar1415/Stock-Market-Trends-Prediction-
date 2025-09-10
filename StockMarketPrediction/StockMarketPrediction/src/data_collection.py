import yfinance as yf
import pandas as pd

def fetch_stock_data(ticker, start_date, end_date):
    """
    Fetch historical stock market data using Yahoo Finance.
    :param ticker: Stock ticker symbol (e.g., 'AAPL' for Apple).
    :param start_date: Start date in 'YYYY-MM-DD' format.
    :param end_date: End date in 'YYYY-MM-DD' format.
    :return: Pandas DataFrame with stock data.
    """
    try:
        stock = yf.download(ticker, start=start_date, end=end_date)
        stock.to_csv(f"data/{ticker}_data.csv")  # Save data
        print(f"✅ Data saved: data/{ticker}_data.csv")
        return stock
    except Exception as e:
        print(f"❌ Error fetching data: {e}")
        return None

# Example usage
if __name__ == "__main__":
    ticker = "AAPL"  # Apple stock
    start_date = "2020-01-01"
    end_date = "2024-01-01"
    df = fetch_stock_data(ticker, start_date, end_date)
    print(df.head())  # Display first few rows
