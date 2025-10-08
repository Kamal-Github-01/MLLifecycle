import json
from datetime import datetime
from typing import Any, Dict

def serialize_json(obj: Any) -> Any:
    """Custom JSON serializer for objects not serializable by default json code"""
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")

def to_json(data: Dict) -> str:
    """Convert dictionary to JSON string with datetime support"""
    return json.dumps(data, default=serialize_json)