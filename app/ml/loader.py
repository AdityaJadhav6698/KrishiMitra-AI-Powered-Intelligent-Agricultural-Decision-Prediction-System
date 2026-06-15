import os
import joblib
import tensorflow as tf

# Suppress TensorFlow logging warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

models = {}
label_encoders = {}

def load_all_models(base_dir):
    """Loads all machine learning and deep learning models on server startup."""
    try:
        # Load Crop recommendation RandomForest model
        crop_path = os.path.join(base_dir, 'models', 'crop_model.pkl')
        if os.path.exists(crop_path):
            models['crop'] = joblib.load(crop_path)
            print("Crop recommendation model loaded.")
        else:
            print(f"Warning: Crop model not found at {crop_path}")
            
        # Load Yield prediction RandomForest model
        yield_path = os.path.join(base_dir, 'models', 'yield_model.pkl')
        if os.path.exists(yield_path):
            models['yield'] = joblib.load(yield_path)
            print("Crop yield model loaded.")
        else:
            print(f"Warning: Yield model not found at {yield_path}")
            
        # Load Market price forecasting LinearRegression model
        market_path = os.path.join(base_dir, 'models', 'market_models.pkl')
        if os.path.exists(market_path):
            models['market'] = joblib.load(market_path)
            print("Market pricing models loaded.")
        else:
            print(f"Warning: Market models not found at {market_path}")
            
        # Load Label Encoders
        for encoder_name in ['crop', 'season', 'state']:
            encoder_path = os.path.join(base_dir, 'models', f'le_{encoder_name}.pkl')
            if os.path.exists(encoder_path):
                label_encoders[encoder_name] = joblib.load(encoder_path)
                print(f"Label encoder '{encoder_name}' loaded.")
            else:
                print(f"Warning: Label encoder '{encoder_name}' not found at {encoder_path}")
                
        # Load Disease detection CNN model
        disease_path = os.path.join(base_dir, 'models', 'disease_model.h5')
        if os.path.exists(disease_path):
            models['disease'] = tf.keras.models.load_model(disease_path)
            print("CNN Plant disease model loaded successfully.")
        else:
            print(f"Warning: Disease model not found at {disease_path}")
            
        print("All KrishiMitra ML/DL models loaded successfully.")
    except Exception as e:
        print(f"Error loading machine learning models: {e}")
