from fastapi import APIRouter, BackgroundTasks
from pydantic import BaseModel
from datetime import datetime
from typing import List, Dict, Any

from app.models import MonitoringData
from app.ml.monitoring import ModelMonitor
from app.websocket.manager import manager
import json

router = APIRouter()

class MonitoringRequest(BaseModel):
    model_id: str
    data: List[Dict[str, Any]]

@router.post("/log")
async def log_monitoring_data(request: MonitoringRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_monitoring_data, request.model_id, request.data)
    return {"message": "Monitoring data received"}

async def process_monitoring_data(model_id: str, data: List[Dict[str, Any]]):
    monitor = ModelMonitor()
    
    for item in data:
        monitoring_data = MonitoringData(
            model_id=model_id,
            timestamp=datetime.now(),
            predictions=item.get("predictions", 0),
            accuracy=item.get("accuracy", 0.0),
            latency_ms=item.get("latency_ms", 0.0),
            throughput=item.get("throughput", 0.0)
        )
        
        # Process monitoring data
        analysis = await monitor.analyze(monitoring_data)
        
        # Broadcast monitoring update
        await manager.broadcast(json.dumps({
            "type": "monitoring_update",
            "model_id": model_id,
            "data": monitoring_data.dict(),
            "analysis": analysis,
            "timestamp": datetime.now().isoformat()
        }))

@router.get("/metrics/{model_id}")
async def get_model_metrics(model_id: str):
    monitor = ModelMonitor()
    metrics = await monitor.get_metrics(model_id)
    return metrics

@router.post("/retrain/{model_id}")
async def trigger_retraining(model_id: str, background_tasks: BackgroundTasks):
    monitor = ModelMonitor()
    should_retrain = await monitor.check_retraining_need(model_id)
    
    if should_retrain:
        background_tasks.add_task(initiate_retraining, model_id)
        return {"message": "Retraining initiated"}
    else:
        return {"message": "No retraining needed at this time"}

async def initiate_retraining(model_id: str):
    # This would integrate with the training pipeline
    await manager.broadcast(json.dumps({
        "type": "retraining_triggered",
        "model_id": model_id,
        "timestamp": datetime.now().isoformat()
    }))