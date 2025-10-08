#!/usr/bin/env python3
"""
RetailML Application Runner
"""
import os
import sys
from app import app, socketio

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('data', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    
    # Check if all required files exist
    required_files = [
        'app.py',
        'ml_models/__init__.py',
        'ml_models/supervised.py',
        'ml_models/unsupervised.py',
        'ml_models/reinforcement.py',
        'ml_models/generative.py',
        'templates/index.html',
        'templates/dashboard.html',
        'utils/data_processor.py'
    ]
    
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print("Error: The following required files are missing:")
        for f in missing_files:
            print(f"  - {f}")
        sys.exit(1)
    
    # Run the application
    print("Starting RetailML application...")
    print("Open your browser and navigate to http://localhost:5000")
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)