
import os
import sys
import logging
from flask import Flask, request, jsonify
import pandas as pd
import joblib

# Ensure we can import from local modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.llm_logic import generate_explanation

app = Flask(__name__)

# Configure Logging
logging.basicConfig(level=logging.INFO)
logger = app.logger

# Load Model Artifacts
MODEL_PATH = os.path.join(os.path.dirname(__file__), '../model/sales_model.pkl')
try:
    model = joblib.load(MODEL_PATH)
    logger.info("Model loaded successfully.")
except Exception as e:
    logger.error(f"Failed to load model from {MODEL_PATH}: {e}")
    model = None

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "model_loaded": model is not None}), 200

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({"error": "Model not active."}), 503
        
    try:
        data = request.json
        # Convert single input dict to DataFrame
        # Expected keys: Region, Sector, EmployeeCount, AdSpend, SeasonalityIndex, PreviousSales
        input_df = pd.DataFrame([data])
        
        prediction = model.predict(input_df)[0]
        prediction = round(prediction, 2)
        
        return jsonify({"prediction": prediction})
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return jsonify({"error": str(e)}), 400

@app.route('/explain', methods=['POST'])
def explain():
    try:
        data = request.json
        features = data.get('features')
        prediction = data.get('prediction')
        
        if not features or not prediction:
            return jsonify({"error": "Missing 'features' or 'prediction' in request body"}), 400
            
        explanation = generate_explanation(features, prediction)
        
        return jsonify({"explanation": explanation})
    except Exception as e:
        logger.error(f"Explanation error: {e}")
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
