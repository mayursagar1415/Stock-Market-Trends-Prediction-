# Predictive Analytics for Stock Market Trends

# Stock Market Trends Prediction using Machine Learning

Welcome to the Stock Market Prediction project! This project uses historical stock data and machine learning (Random Forest) to predict future stock prices. It includes a backend API built with Flask and a simple frontend web app to interact with the model.

## Table of Contents

- [Introduction](#introduction)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Setup & Installation](#setup--installation)
- [Running the Project](#running-the-project)
- [Using the Web App](#using-the-web-app)
- [Troubleshooting](#troubleshooting)
- [License](#license)

## Introduction

This project leverages historical stock market data (downloaded via Yahoo Finance) to train a Random Forest model for predicting future stock prices. The data is preprocessed, engineered with technical indicators, and scaled for training. A Flask API serves predictions that are then displayed in a user-friendly web interface.

## Features

- **Data Collection & Preprocessing:** Uses Yahoo Finance data to obtain historical prices.
- **Feature Engineering:** Adds technical indicators such as moving averages, daily returns, and lag features.
- **Machine Learning Model:** Trains a Random Forest Regressor on normalized data.
- **Flask API:** Serves predictions based on input features.
- **Frontend Web App:** A simple UI built with HTML, CSS, and JavaScript for interacting with the model.
- **Easy Setup:** Step-by-step instructions for beginners to run the entire project locally.

## Project Structure

StockMarketPrediction/ ├── data/ # Folder for raw/processed datasets │ ├── AAPL_full_data.csv # Fresh stock data downloaded via yfinance ├── models/ # Folder for saved model and scalers │ ├── stock_prediction_model.pkl │ ├── scaler_X.pkl │ └── scaler_y.pkl ├── src/ # Source code (data preprocessing, training, etc.) │ ├── data_collection.py │ ├── data_preprocessing.py │ ├── exploratory_analysis.py │ └── feature_engineering.py ├── app.py # Flask backend API ├── index.html # Frontend UI for the web app ├── model_training.ipynb # Jupyter Notebook for training the model ├── README.md # This file └── requirements.txt # List of Python dependencies




## Prerequisites
Before running the project, ensure you have:
- **Python 3.7+** installed.
- Basic knowledge of using the command line.
- (Optional) A virtual environment setup (recommended).

## Setup & Installation
1. **Clone the Repository or Download the Code**  
   Download the project files to your local machine.

2. **Create a Virtual Environment (Optional, but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
3. **Install Dependencies**
pip install -r requirements.txt

Running the Project
1. Train the Model
Using Jupyter Notebook:
Open and run the model_training.ipynb notebook in Google Colab (or locally if your computer is powerful enough). This notebook:
Downloads or loads your raw dataset.
Preprocesses and engineers features.
Scales the data.
Trains a Random Forest model.
Saves the model and scalers to the models/ folder.
Make sure the model training runs without errors and the files stock_prediction_model.pkl, scaler_X.pkl, and scaler_y.pkl are saved.
2. Run the Flask Backend API
Start the Flask Server:
bash
Copy
Edit
python app.py
You should see output similar to:
csharp
Copy
Edit
* Running on http://127.0.0.1:5000/ (Press CTRL+C to quit)
3. Launch the Frontend UI
Open index.html:
Open index.html in your web browser (you can simply double-click it or use a local HTTP server):

bash
Copy
Edit
python -m http.server 8000
Then visit http://127.0.0.1:8000/index.html.

Test the Application:
Enter sample data (see below) and click the "Predict" button. The predicted stock price will display on the page.

Using the Web App
Here are some sample values you can try:

Sample Input:

High: 155
Low: 148
Open: 150
Volume: 5000000
50_MA: 150
200_MA: 145
Daily Return: 0.01
Daily Range: 3
Daily Range %: 0.02
Close Lag 1: 152
Close Lag 2: 151
Close Lag 3: 150
Close Lag 4: 148
Close Lag 5: 147
Click "Predict" to see the predicted stock price (for example, you might get something around $152.94).
