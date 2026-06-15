import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

def generate_crop_data(num_samples=2000):
    np.random.seed(42)
    
    crops = ['Tomato', 'Rice', 'Wheat', 'Cotton', 'Maize', 'Potato', 'Onion', 'Sugarcane']
    data = []
    
    for _ in range(num_samples):
        # Randomly choose a target crop first, then generate features consistent with it
        crop = np.random.choice(crops)
        
        if crop == 'Rice':
            N = np.random.randint(70, 95)
            P = np.random.randint(35, 50)
            K = np.random.randint(35, 50)
            ph = np.random.uniform(5.5, 6.5)
            temp = np.random.uniform(25, 35)
            hum = np.random.uniform(80, 95)
            rainfall = np.random.uniform(150, 250)
        elif crop == 'Wheat':
            N = np.random.randint(50, 75)
            P = np.random.randint(25, 40)
            K = np.random.randint(25, 40)
            ph = np.random.uniform(6.0, 7.0)
            temp = np.random.uniform(15, 23)
            hum = np.random.uniform(50, 70)
            rainfall = np.random.uniform(50, 100)
        elif crop == 'Cotton':
            N = np.random.randint(60, 85)
            P = np.random.randint(30, 50)
            K = np.random.randint(60, 85)
            ph = np.random.uniform(6.0, 8.0)
            temp = np.random.uniform(25, 38)
            hum = np.random.uniform(60, 80)
            rainfall = np.random.uniform(40, 90)
        elif crop == 'Tomato':
            N = np.random.randint(65, 80)
            P = np.random.randint(55, 75)
            K = np.random.randint(45, 65)
            ph = np.random.uniform(6.0, 6.8)
            temp = np.random.uniform(20, 28)
            hum = np.random.uniform(60, 75)
            rainfall = np.random.uniform(60, 120)
        elif crop == 'Maize':
            N = np.random.randint(70, 90)
            P = np.random.randint(40, 55)
            K = np.random.randint(30, 45)
            ph = np.random.uniform(5.8, 6.8)
            temp = np.random.uniform(20, 32)
            hum = np.random.uniform(55, 75)
            rainfall = np.random.uniform(80, 150)
        elif crop == 'Potato':
            N = np.random.randint(45, 65)
            P = np.random.randint(35, 50)
            K = np.random.randint(75, 100)
            ph = np.random.uniform(5.0, 6.0)
            temp = np.random.uniform(15, 22)
            hum = np.random.uniform(65, 80)
            rainfall = np.random.uniform(60, 110)
        elif crop == 'Onion':
            N = np.random.randint(50, 70)
            P = np.random.randint(30, 45)
            K = np.random.randint(40, 60)
            ph = np.random.uniform(6.0, 7.5)
            temp = np.random.uniform(18, 30)
            hum = np.random.uniform(45, 60)
            rainfall = np.random.uniform(30, 70)
        else: # Sugarcane
            N = np.random.randint(90, 120)
            P = np.random.randint(50, 70)
            K = np.random.randint(50, 70)
            ph = np.random.uniform(6.5, 7.8)
            temp = np.random.uniform(26, 36)
            hum = np.random.uniform(70, 85)
            rainfall = np.random.uniform(120, 200)
            
        data.append([N, P, K, ph, temp, hum, rainfall, crop])
        
    df = pd.DataFrame(data, columns=['N', 'P', 'K', 'pH', 'Temperature', 'Humidity', 'Rainfall', 'Label'])
    return df

def train_model():
    os.makedirs('datasets', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    print("Generating synthetic crop dataset...")
    df = generate_crop_data()
    df.to_csv('datasets/crop.csv', index=False)
    print("Dataset saved to datasets/crop.csv")
    
    X = df[['N', 'P', 'K', 'pH', 'Temperature', 'Humidity', 'Rainfall']]
    y = df['Label']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training RandomForestClassifier...")
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model trained. Test Accuracy: {accuracy * 100:.2f}%")
    
    joblib.dump(clf, 'models/crop_model.pkl')
    print("Model saved to models/crop_model.pkl")

if __name__ == '__main__':
    train_model()
