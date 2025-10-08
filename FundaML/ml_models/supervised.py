import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
import joblib
import os

class SalesForecaster:
    def __init__(self):
        self.model = None
        self.model_path = 'models/sales_forecaster.joblib'
        self.load_or_train_model()
        
    def load_or_train_model(self):
        """Load existing model or train a new one if none exists"""
        if os.path.exists(self.model_path):
            self.model = joblib.load(self.model_path)
            print("Sales forecasting model loaded")
        else:
            print("Training new sales forecasting model")
            # For demo purposes, we'll create a simple model
            self.model = RandomForestRegressor(n_estimators=100, random_state=42)
            # In a real scenario, we would train with historical data
            self._train_with_sample_data()
            
    def _train_with_sample_data(self):
        """Train model with sample data for demonstration"""
        # Generate sample data
        np.random.seed(42)
        X = np.random.rand(100, 4)  # Features: previous sales, seasonality, promotions, etc.
        y = 2 * X[:, 0] + 3 * X[:, 1] - 1.5 * X[:, 2] + 0.5 * X[:, 3] + np.random.normal(0, 0.1, 100)
        
        # Train model
        self.model.fit(X, y)
        
        # Save model
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        joblib.dump(self.model, self.model_path)
        
    def predict(self, data):
        """Make sales predictions based on input data"""
        try:
            # Convert input data to feature matrix
            features = np.array([
                data.get('previous_sales', 0),
                data.get('seasonality_index', 0),
                data.get('promotion_impact', 0),
                data.get('price_factor', 0)
            ]).reshape(1, -1)
            
            # Make prediction
            prediction = self.model.predict(features)[0]
            
            return {
                'predicted_sales': float(prediction),
                'confidence': 0.9,  # In a real model, this would be calculated
                'factors': {
                    'previous_sales_impact': 'high',
                    'seasonality_impact': 'medium',
                    'promotion_impact': 'low',
                    'price_impact': 'medium'
                }
            }
        except Exception as e:
            return {'error': str(e)}