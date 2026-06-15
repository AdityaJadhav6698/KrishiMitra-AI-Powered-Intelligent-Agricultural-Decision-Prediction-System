import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sklearn.linear_model import LinearRegression
import joblib

def generate_market_data(num_days=365):
    np.random.seed(202)
    crops = ['Tomato', 'Rice', 'Wheat', 'Cotton', 'Maize', 'Potato', 'Onion', 'Sugarcane']
    
    # Baseline price per quintal (100 kg) in INR
    crop_prices = {
        'Rice': 2200,
        'Wheat': 2100,
        'Cotton': 6800,
        'Tomato': 1800,
        'Maize': 1900,
        'Potato': 1200,
        'Onion': 2000,
        'Sugarcane': 350
    }
    
    start_date = datetime.now() - timedelta(days=num_days)
    data = []
    
    for i in range(num_days):
        current_date = start_date + timedelta(days=i)
        date_str = current_date.strftime('%Y-%m-%d')
        month = current_date.month
        
        for crop in crops:
            base_price = crop_prices[crop]
            
            # Add seasonal variation (e.g. tomatoes are cheaper in summer harvest, onion price peaks in winter)
            seasonality = 1.0
            if crop == 'Onion':
                # Onion price rises in Oct-Dec
                if month in [10, 11, 12]:
                    seasonality = 1.25 + 0.1 * np.sin(i / 10.0)
                elif month in [3, 4, 5]:
                    seasonality = 0.85
            elif crop == 'Tomato':
                # Tomato price spikes in monsoon (Jul-Aug)
                if month in [7, 8]:
                    seasonality = 1.6 + 0.2 * np.cos(i / 5.0)
                elif month in [1, 2]:
                    seasonality = 0.75
            else:
                # Slight general seasonality
                seasonality = 1.0 + 0.08 * np.sin(2 * np.pi * month / 12.0)
                
            # Add general upward trend over the year (inflation)
            trend = 1.0 + (i / num_days) * 0.05
            
            # Noise
            noise = np.random.normal(0, 0.03 * base_price)
            
            price = max(100, int(base_price * seasonality * trend + noise))
            data.append([date_str, crop, price])
            
    df = pd.DataFrame(data, columns=['Date', 'Crop', 'Price'])
    return df

def train_model():
    os.makedirs('datasets', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    print("Generating synthetic market price dataset...")
    df = generate_market_data()
    df.to_csv('datasets/market.csv', index=False)
    print("Dataset saved to datasets/market.csv")
    
    # Train separate simple linear regression models for each crop
    # Features: Day index (0 to 364), Month (1 to 12)
    # Target: Price
    models = {}
    
    # Pre-process dates
    df['Date'] = pd.to_datetime(df['Date'])
    df['DayIndex'] = (df['Date'] - df['Date'].min()).dt.days
    df['Month'] = df['Date'].dt.month
    
    # Create sine/cosine features for month seasonality
    df['Month_Sin'] = np.sin(2 * np.pi * df['Month'] / 12)
    df['Month_Cos'] = np.cos(2 * np.pi * df['Month'] / 12)
    
    features = ['DayIndex', 'Month_Sin', 'Month_Cos']
    
    for crop in df['Crop'].unique():
        crop_df = df[df['Crop'] == crop]
        X = crop_df[features]
        y = crop_df['Price']
        
        reg = LinearRegression()
        reg.fit(X, y)
        models[crop] = reg
        
    # Save the dictionary of models
    joblib.dump(models, 'models/market_models.pkl')
    print("Market models saved to models/market_models.pkl")

if __name__ == '__main__':
    train_model()
