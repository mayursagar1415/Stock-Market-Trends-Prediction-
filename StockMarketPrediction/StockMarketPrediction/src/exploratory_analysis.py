import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_stock_trends(file_path):
    """
    Load preprocessed stock market data and visualize trends.
    :param file_path: Path to the preprocessed CSV file.
    """
    try:
        # Load data
        df = pd.read_csv(file_path)
        df.index = pd.to_datetime(df.index)

        # Plot stock closing price over time
        plt.figure(figsize=(12, 6))
        plt.plot(df['Close'], label="Closing Price", color="blue")
        plt.title("Stock Closing Price Trend")
        plt.xlabel("Date")
        plt.ylabel("Normalized Price")
        plt.legend()
        plt.show()

        # Moving Average (50-day & 200-day)
        df['50_MA'] = df['Close'].rolling(window=50).mean()
        df['200_MA'] = df['Close'].rolling(window=200).mean()

        # Plot Moving Averages
        plt.figure(figsize=(12, 6))
        plt.plot(df['Close'], label="Closing Price", color="blue", alpha=0.6)
        plt.plot(df['50_MA'], label="50-Day MA", color="red")
        plt.plot(df['200_MA'], label="200-Day MA", color="green")
        plt.title("Stock Closing Price with Moving Averages")
        plt.xlabel("Date")
        plt.ylabel("Normalized Price")
        plt.legend()
        plt.show()

        # Correlation Heatmap
        plt.figure(figsize=(8, 5))
        sns.heatmap(df.corr(), annot=True, cmap="coolwarm", linewidths=0.5)
        plt.title("Feature Correlation Heatmap")
        plt.show()

    except Exception as e:
        print(f"❌ Error in data visualization: {str(e)}")

if __name__ == "__main__":
    # Replace with your preprocessed data file path
    data_file = "data/AAPL_data_processed.csv"
    plot_stock_trends(data_file)
