import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def preprocess_stock_data(file_path):
    """
    Load and preprocess stock market data.
    :param file_path: Path to the CSV file containing stock data.
    :return: Preprocessed Pandas DataFrame.
    """
    try:
        # Load data with header at row 0 and skip rows 1 and 2
        df = pd.read_csv(file_path, header=0, skiprows=[1, 2])
        
        # Convert first column to datetime and set as index
        df.iloc[:, 0] = pd.to_datetime(df.iloc[:, 0])
        df.set_index(df.columns[0], inplace=True)
        
        # Drop duplicate rows if any
        df = df.drop_duplicates()
        
        # Fill missing values using forward fill method
        df = df.ffill()

        # Extract useful features from date
        df['Year'] = df.index.year
        df['Month'] = df.index.month
        df['Day'] = df.index.day
        df['DayOfWeek'] = df.index.dayofweek

        # Normalize stock prices using MinMaxScaler
        numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns
        scaler = MinMaxScaler()
        df[numeric_columns] = scaler.fit_transform(df[numeric_columns])
        
        # Save the scaler for later use
        import joblib
        scaler_path = 'models/scaler.pkl'
        os.makedirs(os.path.dirname(scaler_path), exist_ok=True)
        joblib.dump(scaler, scaler_path)
        print(f'✅ Scaler saved: {scaler_path}')

        # Save preprocessed data
        processed_file_path = file_path.replace('.csv', '_processed.csv')
        df.to_csv(processed_file_path)
        print(f'✅ Preprocessed data saved: {processed_file_path}')
        
        return df

    except Exception as e:
        print(f'❌ Error preprocessing data: {str(e)}')
        return None

# Example usage
if __name__ == '__main__':
    input_file = 'data/AAPL_data.csv'  # Change the filename as needed
    df = preprocess_stock_data(input_file)
    if df is not None:
        print(df.head())  # Display first few rows
    else:
        print('Failed to preprocess data. Please check the error message above.')
