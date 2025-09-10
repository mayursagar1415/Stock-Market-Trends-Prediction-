import pandas as pd
import numpy as np

def add_technical_indicators(df):
    """
    Adds technical indicators like Moving Averages, RSI, and MACD.
    :param df: Pandas DataFrame containing stock data.
    :return: DataFrame with new features.
    """
    try:
        # Moving Averages
        df['50_MA'] = df['Close'].rolling(window=50).mean()
        df['200_MA'] = df['Close'].rolling(window=200).mean()

        # Relative Strength Index (RSI)
        delta = df['Close'].diff(1)
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))

        # MACD (Moving Average Convergence Divergence)
        df['MACD'] = df['Close'].ewm(span=12, adjust=False).mean() - df['Close'].ewm(span=26, adjust=False).mean()
        df['Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()

        # Daily Returns
        df['Daily_Return'] = df['Close'].pct_change()

        # Lag Features (Previous days' close prices)
        for lag in range(1, 6):
            df[f'Close_Lag_{lag}'] = df['Close'].shift(lag)

        # Drop NaN values created due to rolling calculations
        df = df.dropna()

        return df

    except Exception as e:
        print(f"❌ Error in feature engineering: {e}")
        return None

# Example usage
if __name__ == "__main__":
    input_file = "data/AAPL_data_processed.csv"  # Processed dataset
    output_file = "data/AAPL_data_features.csv"

    # Read CSV file with first column as index and parse it as date
    df = pd.read_csv(input_file, index_col=0, parse_dates=True)
    df = add_technical_indicators(df)

    if df is not None:
        df.to_csv(output_file)
        print(f"✅ Feature engineered data saved: {output_file}")
    else:
        print(f"❌ Feature engineering failed: {e}")
