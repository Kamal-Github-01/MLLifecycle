import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import joblib
import os

class CustomerSegmentation:
    def __init__(self):
        self.model = None
        self.scaler = None
        self.model_path = 'models/customer_segmentation.joblib'
        self.scaler_path = 'models/customer_scaler.joblib'
        self.load_or_train_model()
        
    def load_or_train_model(self):
        """Load existing model or train a new one if none exists"""
        if os.path.exists(self.model_path) and os.path.exists(self.scaler_path):
            self.model = joblib.load(self.model_path)
            self.scaler = joblib.load(self.scaler_path)
            print("Customer segmentation model loaded")
        else:
            print("Training new customer segmentation model")
            # For demo purposes, we'll create a simple model
            self.model = KMeans(n_clusters=4, random_state=42)
            self.scaler = StandardScaler()
            # In a real scenario, we would train with customer data
            self._train_with_sample_data()
            
    def _train_with_sample_data(self):
        """Train model with sample data for demonstration"""
        # Generate sample data
        np.random.seed(42)
        # Features: recency, frequency, monetary value, age, etc.
        X = np.random.rand(200, 5)
        
        # Scale data
        X_scaled = self.scaler.fit_transform(X)
        
        # Train model
        self.model.fit(X_scaled)
        
        # Save model and scaler
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        joblib.dump(self.model, self.model_path)
        joblib.dump(self.scaler, self.scaler_path)
        
    def cluster(self, data):
        """Segment customers based on input data"""
        try:
            # Convert input data to feature matrix
            features = np.array([
                data.get('recency', 0),  # Days since last purchase
                data.get('frequency', 0),  # Number of purchases
                data.get('monetary', 0),  # Total spend
                data.get('age', 0),
                data.get('engagement_score', 0)
            ]).reshape(1, -1)
            
            # Scale features
            features_scaled = self.scaler.transform(features)
            
            # Predict cluster
            cluster = int(self.model.predict(features_scaled)[0])
            
            # Map cluster to meaningful segment
            segments = ['High-Value', 'Loyal', 'Potential', 'At-Risk']
            segment = segments[cluster]
            
            return {
                'customer_segment': segment,
                'segment_id': cluster,
                'segment_characteristics': {
                    'spending_level': 'high' if cluster == 0 else 'medium' if cluster == 1 else 'low',
                    'loyalty': 'high' if cluster == 1 else 'medium' if cluster == 2 else 'low',
                    'churn_risk': 'high' if cluster == 3 else 'low'
                }
            }
        except Exception as e:
            return {'error': str(e)}