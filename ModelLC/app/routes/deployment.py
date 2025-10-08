from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel
import uuid
from datetime import datetime

from app.models import ModelMetadata, ModelStatus, DeploymentRequest
from app.ml.deployment import ModelDeployer
from app.database import models_db
from app.websocket.manager import manager
import json

router = APIRouter()

class DeploymentResponse(BaseModel):
    deployment_id: str
    status: str
    message: str

@router.post("/deploy", response_model=DeploymentResponse)
async def deploy_model(request: DeploymentRequest, background_tasks: BackgroundTasks):
    if request.model_id not in models_db:
        raise HTTPException(status_code=404, detail="Model not found")
    
    if models_db[request.model_id].status != ModelStatus.TRAINED:
        raise HTTPException(status_code=400, detail="Model must be trained before deployment")
    
    deployment_id = str(uuid.uuid4())
    
    # Update model status
    models_db[request.model_id].status = ModelStatus.DEPLOYING
    models_db[request.model_id].updated_at = datetime.now()
    
    # Start deployment in background
    background_tasks.add_task(deploy_model_task, request.model_id, request.environment)
    
    # Broadcast deployment start
    await manager.broadcast(json.dumps({
        "type": "deployment_started",
        "model_id": request.model_id,
        "deployment_id": deployment_id,
        "environment": request.environment,
        "timestamp": datetime.now().isoformat()
    }))
    
    return DeploymentResponse(
        deployment_id=deployment_id,
        status="deployment_started",
        message=f"Deployment started for model {request.model_id}"
    )

async def deploy_model_task(model_id: str, environment: str):
    try:
        deployer = ModelDeployer()
        
        # Deploy model
        deployment_info = await deployer.deploy(model_id, environment)
        
        # Update model metadata
        models_db[model_id].status = ModelStatus.DEPLOYED
        models_db[model_id].deployment_info = deployment_info
        models_db[model_id].updated_at = datetime.now()
        
        # Broadcast deployment completion
        await manager.broadcast(json.dumps({
            "type": "deployment_completed",
            "model_id": model_id,
            "deployment_info": deployment_info,
            "timestamp": datetime.now().isoformat()
        }))
        
    except Exception as e:
        # Update status to error
        models_db[model_id].status = ModelStatus.ERROR
        models_db[model_id].updated_at = datetime.now()
        
        # Broadcast error
        await manager.broadcast(json.dumps({
            "type": "deployment_error",
            "model_id": model_id,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }))

@router.get("/status/{model_id}")
async def get_deployment_status(model_id: str):
    if model_id not in models_db:
        raise HTTPException(status_code=404, detail="Model not found")
    
    return {
        "status": models_db[model_id].status,
        "deployment_info": models_db[model_id].deployment_info
    }