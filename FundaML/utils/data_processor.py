import pandas as pd
import numpy as np
import json
import os
from datetime import datetime

class DataProcessor:
    def __init__(self):
        self.data_dir = 'data'
        os.makedirs(self.data_dir, exist_ok=True)
        
    def load_data(self, file_name):
        """Load data from file"""
        file_path = os.path.join(self.data_dir, file_name)
        if not os.path.exists(file_path):
            return None
            
        if file_name.endswith('.csv'):
            return pd.read_csv(file_path)
        elif file_name.endswith('.json'):
            with open(file_path, 'r') as f:
                return json.load(f)
        else:
            raise ValueError(f"Unsupported file format: {file_name}")
    
    def save_data(self, data, file_name):
        """Save data to file"""
        file_path = os.path.join(self.data_dir, file_name)
        
        if isinstance(data, pd.DataFrame):
            data.to_csv(file_path, index=False)
        elif isinstance(data, (dict, list)):
            with open(file_path, 'w') as f:
                json.dump(data, f)
        else:
            raise ValueError(f"Unsupported data type: {type(data)}")
    
    def preprocess_sales_data(self, data):
        """Preprocess sales data for forecasting"""
        if isinstance(data, dict):
            # Convert dict to DataFrame
            df = pd.DataFrame([data])
        else:
            df = pd.DataFrame(data)
        
        # Handle missing values
        df.fillna(0, inplace=True)
        
        # Feature engineering
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'])
            df['day_of_week'] = df['date'].dt.dayofweek
            df['month'] = df['date'].dt.month
            df['year'] = df['date'].dt.year
        
        return df
    
    def preprocess_customer_data(self, data):
        """Preprocess customer data for segmentation"""
        if isinstance(data, dict):
            # Convert dict to DataFrame
            df = pd.DataFrame([data])
        else:
            df = pd.DataFrame(data)
        
        # Handle missing values
        df.fillna(0, inplace=True)
        
        # Feature engineering
        if 'last_purchase_date' in df.columns:
            df['last_purchase_date'] = pd.to_datetime(df['last_purchase_date'])
            df['recency'] = (datetime.now() - df['last_purchase_date']).dt.days
        
        return df
    
    def log_prediction(self, model_type, input_data, prediction):
        """Log prediction for auditing and improvement"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'model_type': model_type,
            'input_data': input_data,
            'prediction': prediction
        }
        
        log_file = os.path.join(self.data_dir, f"{model_type}_predictions.json")
        
        # Load existing logs
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                logs = json.load(f)
        else:
            logs = []
        
        # Add new log
        logs.append(log_entry)
        
        # Save logs
        with open(log_file, 'w') as f:
            json.dump(logs, f)