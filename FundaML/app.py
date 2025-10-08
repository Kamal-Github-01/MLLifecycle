from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO
import os
import json
from datetime import datetime

# Import ML modules
from ml_models.supervised import SalesForecaster
from ml_models.unsupervised import CustomerSegmentation
from ml_models.reinforcement import InventoryManager
from ml_models.generative import ProductRecommender

app = Flask(__name__)
app.config['SECRET_KEY'] = 'retailml-secret-key'
socketio = SocketIO(app)

# Initialize ML models
sales_forecaster = SalesForecaster()
customer_segmentation = CustomerSegmentation()
inventory_manager = InventoryManager()
product_recommender = ProductRecommender()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# API endpoints for each ML paradigm
@app.route('/api/forecast', methods=['POST'])
def forecast_sales():
    data = request.json
    forecast = sales_forecaster.predict(data)
    return jsonify(forecast)

@app.route('/api/segment', methods=['POST'])
def segment_customers():
    data = request.json
    segments = customer_segmentation.cluster(data)
    return jsonify(segments)

@app.route('/api/optimize-inventory', methods=['POST'])
def optimize_inventory():
    data = request.json
    action = inventory_manager.get_action(data)
    return jsonify(action)

@app.route('/api/recommend', methods=['POST'])
def recommend_products():
    data = request.json
    recommendations = product_recommender.generate(data)
    return jsonify(recommendations)

# Real-time updates via WebSockets
@socketio.on('connect')
def handle_connect():
    print('Client connected')

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

@socketio.on('data_update')
def handle_data_update(data):
    # Process real-time data updates
    # Update ML models if needed
    socketio.emit('model_update', {'status': 'Models updated', 'timestamp': str(datetime.now())})

if __name__ == '__main__':
    # Create necessary directories if they don't exist
    os.makedirs('data', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    # Start the Flask app with SocketIO
    socketio.run(app, debug=True)