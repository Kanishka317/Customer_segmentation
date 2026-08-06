import os
import joblib
import numpy as np


# Dynamically obtain the root directory path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load pre-trained .pkl files generated from Google Colab
MODEL_PATH = os.path.join('model', 'model (1).pkl')
SCALER_PATH = os.path.join('model', 'scaler (2).pkl')

def predict_segment(gender, age, income, spending):
    """
    Encodes gender, scales inputs using scaler.pkl, 
    and predicts cluster using model.pkl.
    """
    # 1. Convert categorical input to numeric (Male = 1, Female = 0)
    gender_numeric = 1 if str(gender).strip().lower() == 'male' else 0

    # 2. Reshape into 2D array matching model input shape: [Gender, Age, Income, Spending]
    features = np.array([[gender_numeric, age, income, spending]])

    # 3. Load Colab models and predict
    if os.path.exists('model (1).pkl') and os.path.exists('scaler (2).pkl'):
        scaler = joblib.load('scaler (2).pkl')
        model = joblib.load('model (1).pkl')
        
        # Scale features using StandardScaler from Colab
        scaled_features = scaler.transform(features)
        
        # Predict cluster ID
        cluster_id = model.predict(scaled_features)[0]
        return int(cluster_id)
    else:
        # Fallback heuristic logic if .pkl files are temporarily missing
        if income > 70 and spending > 60:
            return 1
        elif income > 70 and spending <= 40:
            return 0
        elif income <= 40 and spending > 60:
            return 2
        elif income <= 40 and spending <= 40:
            return 3
        else:
            return 4
