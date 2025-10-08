#!/bin/bash

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Create necessary directories
mkdir -p models
mkdir -p frontend/src
mkdir -p frontend/public

# Install frontend dependencies
cd frontend
npm install
cd ..

echo "Setup complete! To start the application:"
echo "1. Backend: python main.py"
echo "2. Frontend: cd frontend && npm start"