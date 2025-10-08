import asyncio
from datetime import datetime, timedelta
from typing import Dict, List
import numpy as np

class ModelMonitor:
    def __init__(self):
        self.metrics_history = {}
    
    async def analyze(self, monitoring_data):
        model_id = monitoring_data.model_id
        
        if model_id not in self.metrics_history:
            self.metrics_history[model_id] = []
        
        # Store metrics
        self.metrics_history[model_id].append({
            "timestamp": monitoring_data.timestamp,
            "accuracy": monitoring_data.accuracy,
            "latency": monitoring_data.latency_ms,
            "throughput": monitoring_data.throughput,
            "predictions": monitoring_data.predictions
        })
        
        # Keep only last 1000 records
        if len(self.metrics_history[model_id]) > 1000:
            self.metrics_history[model_id] = self.metrics_history[model_id][-1000:]
        
        # Perform analysis
        analysis = {
            "drift_detected": await self._check_drift(model_id),
            "performance_alert": await self._check_performance(model_id),
            "data_quality_issues": await self._check_data_quality(model_id),
            "timestamp": datetime.now().isoformat()
        }
        
        return analysis
    
    async def _check_drift(self, model_id):
        # Simulate drift detection
        await asyncio.sleep(0.1)
        return len(self.metrics_history.get(model_id, [])) > 50 and np.random.random() < 0.1
    
    async def _check_performance(self, model_id):
        # Check if accuracy drops below threshold
        metrics = self.metrics_history.get(model_id, [])
        if not metrics:
            return False
        
        recent_accuracy = [m["accuracy"] for m in metrics[-10:]]
        if len(recent_accuracy) < 5:
            return False
        
        avg_accuracy = np.mean(recent_accuracy)
        return avg_accuracy < 0.7  # Threshold for performance alert
    
    async def _check_data_quality(self, model_id):
        # Simulate data quality checks
        await asyncio.sleep(0.1)
        return np.random.random() < 0.05
    
    async def get_metrics(self, model_id):
        metrics = self.metrics_history.get(model_id, [])
        return {
            "total_predictions": sum(m["predictions"] for m in metrics),
            "avg_accuracy": np.mean([m["accuracy"] for m in metrics]) if metrics else 0,
            "avg_latency": np.mean([m["latency"] for m in metrics]) if metrics else 0,
            "total_throughput": sum(m["throughput"] for m in metrics),
            "metrics_count": len(metrics)
        }
    
    async def check_retraining_need(self, model_id):
        # Check if retraining is needed based on metrics
        metrics = self.metrics_history.get(model_id, [])
        if len(metrics) < 20:
            return False
        
        recent_acc = [m["accuracy"] for m in metrics[-20:]]
        if np.mean(recent_acc) < 0.75:  # Accuracy threshold
            return True
        
        # Check for consistent performance degradation
        if len(metrics) >= 50:
            first_half = [m["accuracy"] for m in metrics[-50:-25]]
            second_half = [m["accuracy"] for m in metrics[-25:]]
            if np.mean(second_half) < np.mean(first_half) - 0.05:  # 5% degradation
                return True
        
        return False