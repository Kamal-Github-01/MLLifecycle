from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class ModelStatus(str, Enum):
    TRAINING = "training"
    TRAINED = "trained"
    DEPLOYING = "deploying"
    DEPLOYED = "deployed"
    MONITORING = "monitoring"
    RETRAINING = "retraining"
    ERROR = "error"

class TrainingConfig(BaseModel):
    model_type: str = "random_forest"
    hyperparameters: Dict[str, Any] = {}
    validation_split: float = 0.2
    test_split: float = 0.2

class ModelMetadata(BaseModel):
    model_id: str
    model_name: str
    version: str
    status: ModelStatus
    created_at: datetime
    updated_at: datetime
    metrics: Dict[str, float] = {}
    training_config: TrainingConfig
    deployment_info: Optional[Dict[str, Any]] = None

class TrainingRequest(BaseModel):
    model_name: str
    config: TrainingConfig

class DeploymentRequest(BaseModel):
    model_id: str
    environment: str = "production"

class MonitoringData(BaseModel):
    model_id: str
    timestamp: datetime
    predictions: int
    accuracy: float
    latency_ms: float
    throughput: float