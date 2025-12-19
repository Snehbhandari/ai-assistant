import json
import os
from datetime import datetime
from typing import Dict, Any

CRM_DB_PATH = "crm_logs.json"

class CRMLogger:
    def __init__(self, db_path: str = CRM_DB_PATH):
        self.db_path = db_path
        self._ensure_db()

    def _ensure_db(self):
        if not os.path.exists(self.db_path):
            with open(self.db_path, "w") as f:
                json.dump([], f)

    def log_interaction(self, user_message: str, bot_response: str, metadata: Dict[str, Any] = None):
        entry = {
            "timestamp": datetime.now().isoformat(),
            "user_message": user_message,
            "bot_response": bot_response,
            "metadata": metadata or {}
        }
        
        with open(self.db_path, "r+") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
            
            data.append(entry)
            
            f.seek(0)
            json.dump(data, f, indent=4)
            f.truncate()

    def get_logs(self):
        with open(self.db_path, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
