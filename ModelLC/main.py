from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import asyncio
import json
from datetime import datetime
import uuid
from typing import Dict, List

from app.routes import training, deployment, monitoring
from app.websocket.manager import ConnectionManager

app = FastAPI(title="ML Model Lifecycle Manager", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(training.router, prefix="/api/training", tags=["training"])
app.include_router(deployment.router, prefix="/api/deployment", tags=["deployment"])
app.include_router(monitoring.router, prefix="/api/monitoring", tags=["monitoring"])

# WebSocket manager
manager = ConnectionManager()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            # Handle incoming messages
            message = json.loads(data)
            if message.get("type") == "ping":
                await websocket.send_text(json.dumps({"type": "pong"}))
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.get("/")
async def read_index():
    return FileResponse("frontend/build/index.html")

# Mount static files
app.mount("/", StaticFiles(directory="frontend/build"), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)