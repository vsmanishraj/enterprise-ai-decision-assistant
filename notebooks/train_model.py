
import pandas as pd
import numpy as np
import joblib
import json
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, r2_score

def train_pipeline():
    print("Starting Training Pipeline...")
    
    # Load Data
    data_path = 'data/enterprise_sales.csv'
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"{data_path} not found.")
        
    df = pd.read_csv(data_path)
    
    # Feature Engineering / Preprocessing
    X = df.drop(['SalesRevenue', 'Date'], axis=1) # Drop Target and Date (simplified)
    y = df['SalesRevenue']
    
    # Numeric features
    numeric_features = ['EmployeeCount', 'AdSpend', 'SeasonalityIndex', 'PreviousSales']
    
    # Categorical features
    categorical_features = ['Region', 'Sector']
    
    # Create Transformers
    numeric_transformer = StandardScaler()
    categorical_transformer = OneHotEncoder(handle_unknown='ignore')
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ])
    
    # Model
    model = Pipeline(steps=[('preprocessor', preprocessor),
                            ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))])
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train
    print("Fitting model...")
    model.fit(X_train, y_train)
    
    # Evaluate
    print("Evaluating model...")
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)
    
    metrics = {
        'rmse': round(rmse, 2),
        'r2': round(r2, 4)
    }
    
    print(f"Metrics: {metrics}")
    
    # Save Artifacts
    model_dir = 'model'
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
        
    joblib.dump(model, os.path.join(model_dir, 'sales_model.pkl'))
    
    with open(os.path.join(model_dir, 'metrics.json'), 'w') as f:
        json.dump(metrics, f)
        
    print("Model and metrics saved successfully.")

if __name__ == "__main__":
    train_pipeline()
