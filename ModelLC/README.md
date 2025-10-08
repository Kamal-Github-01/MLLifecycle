# Real-time ML Model Lifecycle Management System

A comprehensive full-stack application demonstrating the complete machine learning model lifecycle with real-time monitoring, training, deployment, and automated retraining capabilities.

## 🚀 Features

### Core Lifecycle Stages
- **Model Training**: Automated training with hyperparameter optimization
- **Model Deployment**: One-click deployment to production environments
- **Real-time Monitoring**: Live performance metrics and drift detection
- **Automated Retraining**: Intelligent retraining triggers based on performance degradation
- **WebSocket Integration**: Real-time updates across all lifecycle stages

### Advanced Capabilities
- **Hyperparameter Tuning**: Grid search with cross-validation
- **Performance Metrics**: Accuracy, precision, recall, F1-score tracking
- **Drift Detection**: Automated concept drift detection
- **Real-time Dashboard**: Live visualization of model performance
- **Model Versioning**: Complete model metadata and version tracking

## 🏗️ Architecture

### Backend (FastAPI)
- **Framework**: FastAPI with ASGI support
- **Real-time Communication**: WebSocket for live updates
- **API Design**: RESTful endpoints with Pydantic models
- **CORS Enabled**: Cross-origin resource sharing for frontend integration

### Machine Learning Pipeline
- **Library**: Scikit-learn for model training and evaluation
- **Algorithm**: Random Forest Classifier with hyperparameter tuning
- **Data Generation**: Synthetic data creation for demonstration
- **Model Persistence**: Joblib serialization for model storage

### Frontend (React)
- **Framework**: React 18 with Material-UI
- **Visualization**: Recharts for real-time metrics display
- **WebSocket Client**: Socket.io for real-time communication
- **Responsive Design**: Mobile-friendly dashboard interface

## 📁 Project Structure

1. **Install dependencies**:
   ```bash
   chmod +x setup.sh
   ./setup.sh




## 🔧 Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn

### Backend Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt

# Start the backend server
python main.py
```

### Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install npm dependencies
npm install

# Start the development server
npm start
```

### Access Points
- **Backend API**: http://localhost:8000
- **Frontend Dashboard**: http://localhost:3000
- **API Documentation**: http://localhost:8000/docs (Swagger UI)

## 📊 API Endpoints

### Training Routes (`/api/training`)
- `POST /start` - Initiate model training with configuration
- `GET /status/{model_id}` - Get training status and metrics
- `GET /models` - List all trained models

### Deployment Routes (`/api/deployment`)
- `POST /deploy` - Deploy a trained model to production
- `GET /status/{model_id}` - Check deployment status

### Monitoring Routes (`/api/monitoring`)
- `POST /log` - Log monitoring data for analysis
- `GET /metrics/{model_id}` - Get performance metrics
- `POST /retrain/{model_id}` - Trigger model retraining

### WebSocket Endpoint (`/ws`)
- Real-time bidirectional communication
- Training progress updates
- Deployment status notifications
- Monitoring data streaming

## 🎯 Usage Guide

### 1. Model Training
```bash
# Start a new training job
curl -X POST "http://localhost:8000/api/training/start" \
  -H "Content-Type: application/json" \
  -d '{
    "model_name": "CustomerChurnPredictor",
    "config": {
      "model_type": "random_forest",
      "hyperparameters": {
        "n_estimators": 100,
        "max_depth": 10
      },
      "validation_split": 0.2,
      "test_split": 0.2
    }
  }'
```

### 2. Model Deployment
```bash
# Deploy a trained model
curl -X POST "http://localhost:8000/api/deployment/deploy" \
  -H "Content-Type: application/json" \
  -d '{
    "model_id": "your-model-id-here",
    "environment": "production"
  }'
```

### 3. Real-time Monitoring
```bash
# Send monitoring data
curl -X POST "http://localhost:8000/api/monitoring/log" \
  -H "Content-Type: application/json" \
  -d '{
    "model_id": "your-model-id-here",
    "data": [
      {
        "predictions": 1000,
        "accuracy": 0.85,
        "latency_ms": 45.2,
        "throughput": 22.1
      }
    ]
  }'
```

## 🔍 Monitoring & Retraining Logic

### Performance Metrics Tracking
- **Accuracy**: Model prediction accuracy over time
- **Latency**: Inference response time in milliseconds
- **Throughput**: Predictions per second capacity
- **Predictions**: Total prediction count

### Automated Retraining Triggers
- **Accuracy Threshold**: Retrain when accuracy drops below 75%
- **Performance Degradation**: 5% accuracy drop over consecutive periods
- **Drift Detection**: Statistical concept drift identification
- **Data Quality**: Anomaly detection in input data patterns

## 🎨 Dashboard Features

### Real-time Visualizations
- **Training Progress**: Live updates during model training
- **Deployment Status**: Instant deployment status changes
- **Performance Metrics**: Real-time accuracy and latency charts
- **Alert System**: Visual notifications for critical events

### Interactive Controls
- **Training Configuration**: Customizable hyperparameters
- **Deployment Management**: One-click model deployment
- **Monitoring Settings**: Adjustable alert thresholds
- **Retraining Triggers**: Manual retraining initiation

## 🛠️ Technical Implementation

### Model Training Pipeline
```python
# Hyperparameter optimization with GridSearchCV
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [None, 10, 20],
    'min_samples_split': [2, 5, 10]
}

# Cross-validation with 5 folds
grid_search = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid,
    cv=5,
    scoring='accuracy'
)
```

### Real-time Communication
```python
# WebSocket broadcast to all connected clients
async def broadcast(self, message: str):
    for connection in self.active_connections:
        try:
            await connection.send_text(message)
        except:
            self.disconnect(connection)
```

### Monitoring Analytics
```python
# Drift detection algorithm
async def _check_drift(self, model_id):
    metrics = self.metrics_history.get(model_id, [])
    if len(metrics) > 50:
        # Statistical analysis for concept drift
        return self._detect_statistical_drift(metrics)
    return False
```

## 📈 Performance Considerations

### Scalability
- **Horizontal Scaling**: Stateless API design for easy scaling
- **Database**: Ready for PostgreSQL/MongoDB integration
- **Caching**: Redis support for session management
- **Async Processing**: Celery integration for background tasks

### Optimization
- **Model Serialization**: Efficient joblib storage format
- **WebSocket Efficiency**: Connection pooling and heartbeat机制
- **Memory Management**: Limited history retention (1000 records per model)
- **Batch Processing**: Efficient monitoring data processing

## 🔮 Future Enhancements

### Planned Features
- **A/B Testing**: Canary deployments and traffic splitting
- **Model Registry**: Complete model version management
- **Advanced Monitoring**: Integration with Prometheus/Grafana
- **Data Pipeline**: Automated data collection and preprocessing
- **Explainability**: SHAP values and model interpretability

### Integration Points
- **MLflow**: Experiment tracking and model registry
- **Kubernetes**: Container orchestration for scaling
- **AWS SageMaker**: Cloud-based training and deployment
- **TensorFlow/PyTorch**: Deep learning model support

## 🐛 Troubleshooting

### Common Issues
1. **Port Conflicts**: Ensure ports 8000 and 3000 are available
2. **Dependency Issues**: Use exact versions from requirements.txt
3. **CORS Errors**: Verify backend CORS configuration
4. **WebSocket Connection**: Check firewall settings for WS protocol

### Debug Mode
```bash
# Enable debug logging
UVICORN_LOG_LEVEL=debug python main.py

# Frontend development mode
npm start
```

## 📝 License & Contribution

This project is open for contributions. Please follow standard coding practices and include tests for new features.

## 🤝 Support

For support and questions:
1. Check the API documentation at `/docs`
2. Review the application logs for error details
3. Verify all dependencies are correctly installed

---

**Note**: This is a demonstration application. For production use, consider implementing proper authentication, database persistence, and additional security measures.