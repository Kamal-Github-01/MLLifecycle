from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import uuid
import asyncio
from datetime import datetime

from app.models import ModelMetadata, ModelStatus, TrainingRequest, TrainingConfig
from app.ml.pipeline import ModelTrainer
from app.database import models_db
from app.websocket.manager import manager
import json

router = APIRouter()

class TrainingResponse(BaseModel):
    model_id: str
    status: str
    message: str

@router.post("/start", response_model=TrainingResponse)
async def start_training(request: TrainingRequest, background_tasks: BackgroundTasks):
    model_id = str(uuid.uuid4())
    
    # Create model metadata
    model_metadata = ModelMetadata(
        model_id=model_id,
        model_name=request.model_name,
        version="1.0.0",
        status=ModelStatus.TRAINING,
        created_at=datetime.now(),
        updated_at=datetime.now(),
        training_config=request.config
    )
    
    # Store in database
    models_db[model_id] = model_metadata
    
    # Start training in background
    background_tasks.add_task(train_model, model_id, request.config)
    
    # Broadcast training start
    await manager.broadcast(json.dumps({
        "type": "training_started",
        "model_id": model_id,
        "model_name": request.model_name,
        "timestamp": datetime.now().isoformat()
    }))
    
    return TrainingResponse(
        model_id=model_id,
        status="training_started",
        message=f"Training started for model {request.model_name}"
    )

async def train_model(model_id: str, config: TrainingConfig):
    try:
        trainer = ModelTrainer()
        
        # Update status to training
        models_db[model_id].status = ModelStatus.TRAINING
        models_db[model_id].updated_at = datetime.now()
        
        # Broadcast progress
        await manager.broadcast(json.dumps({
            "type": "training_progress",
            "model_id": model_id,
            "progress": 0,
            "message": "Starting data preprocessing",
            "timestamp": datetime.now().isoformat()
        }))
        
        # Train model
        metrics = await trainer.train(config)
        
        # Update model metadata
        models_db[model_id].status = ModelStatus.TRAINED
        models_db[model_id].metrics = metrics
        models_db[model_id].updated_at = datetime.now()
        
        # Broadcast completion
        await manager.broadcast(json.dumps({
            "type": "training_completed",
            "model_id": model_id,
            "metrics": metrics,
            "timestamp": datetime.now().isoformat()
        }))
        
    except Exception as e:
        # Update status to error
        models_db[model_id].status = ModelStatus.ERROR
        models_db[model_id].updated_at = datetime.now()
        
        # Broadcast error
        await manager.broadcast(json.dumps({
            "type": "training_error",
            "model_id": model_id,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }))

@router.get("/status/{model_id}")
async def get_training_status(model_id: str):
    if model_id not in models_db:
        raise HTTPException(status_code=404, detail="Model not found")
    
    return models_db[model_id]

@router.get("/models")
async def get_all_models():
    return list(models_db.values())