import os
import json
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score, mean_absolute_error
import joblib

def generate_yield_data(num_samples=2000):
    np.random.seed(101)
    
    crops = ['Tomato', 'Rice', 'Wheat', 'Cotton', 'Maize', 'Potato', 'Onion', 'Sugarcane']
    seasons = ['Kharif', 'Rabi', 'Summer', 'Whole Year']
    states = ['Maharashtra', 'Uttar Pradesh', 'Punjab', 'Andhra Pradesh', 'Gujarat', 'Tamil Nadu', 'Karnataka']
    
    data = []
    
    # Baseline yield (tons/acre) for each crop
    crop_baselines = {
        'Rice': 1.8,
        'Wheat': 1.6,
        'Cotton': 0.8,
        'Tomato': 8.5,
        'Maize': 2.2,
        'Potato': 9.0,
        'Onion': 6.5,
        'Sugarcane': 32.0
    }
    
    for _ in range(num_samples):
        crop = np.random.choice(crops)
        season = np.random.choice(seasons)
        state = np.random.choice(states)
        area = np.random.uniform(1.0, 25.0)
        
        # Environmental conditions
        rainfall = np.random.uniform(40, 250)
        temp = np.random.uniform(15, 38)
        pesticide = np.random.uniform(0.5, 6.0) # kg per acre
        
        # Calculate yield using baseline + factors + noise
        base = crop_baselines[crop]
        
        # Rainfall effect
        rain_factor = 1.0
        if crop == 'Rice' and rainfall < 120:
            rain_factor = 0.7
        elif crop == 'Wheat' and rainfall > 150:
            rain_factor = 0.8
            
        # Temperature effect
        temp_factor = 1.0
        if temp > 35 or temp < 12:
            temp_factor = 0.75
            
        # Pesticide effect (too low leads to crop loss, optimal is around 2-4, too high has diminishing returns)
        pest_factor = 0.7 if pesticide < 1.5 else (1.1 if pesticide <= 4.0 else 0.95)
        
        noise = np.random.normal(0, 0.05 * base)
        
        # yield per acre
        yield_per_acre = max(0.1, base * rain_factor * temp_factor * pest_factor + noise)
        
        # Total production in tons
        production = yield_per_acre * area
        
        data.append([crop, season, area, state, rainfall, temp, pesticide, yield_per_acre, production])
        
    df = pd.DataFrame(data, columns=['Crop', 'Season', 'Area', 'State', 'Rainfall', 'Temperature', 'Pesticide', 'Yield', 'Production'])
    return df

def train_model():
    os.makedirs('datasets', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    print("Generating synthetic yield dataset...")
    df = generate_yield_data()
    df.to_csv('datasets/yield.csv', index=False)
    print("Dataset saved to datasets/yield.csv")
    
    # Label encode categorical features
    encoders = {}
    df_encoded = df.copy()
    
    for col in ['Crop', 'Season', 'State']:
        le = LabelEncoder()
        df_encoded[col] = le.fit_transform(df[col])
        encoders[col] = le
        # Save classes for reference
        joblib.dump(le, f'models/le_{col.lower()}.pkl')
    
    # Features and target (predicting Yield in tons/acre)
    X = df_encoded[['Crop', 'Season', 'Area', 'State', 'Rainfall', 'Temperature', 'Pesticide']]
    y = df_encoded['Yield']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training RandomForestRegressor...")
    reg = RandomForestRegressor(n_estimators=100, random_state=42)
    reg.fit(X_train, y_train)
    
    y_pred = reg.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    print(f"Model trained. R2 Score: {r2:.4f}, MAE: {mae:.4f} tons/acre")
    
    # Save the model
    joblib.dump(reg, 'models/yield_model.pkl')
    print("Model saved to models/yield_model.pkl")

if __name__ == '__main__':
    train_model()
