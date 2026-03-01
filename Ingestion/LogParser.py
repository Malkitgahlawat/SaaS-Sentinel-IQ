import json
from datetime import datetime

def load_logs(file_path="logs.json"):
    with open(file_path) as f:
        return json.load(f)

def normalize_logs(raw_logs):
    normalized = []

    for log in raw_logs:
        try:
            event = {
                "event_id": log.get("event_id"),
                "timestamp": datetime.fromisoformat(log["timestamp"]),
                "user_id": log.get("user_id"),
                "user_name": log.get("user_name", "Unknown"),
                "department": log.get("department", "Unknown"),
                "domain": log.get("domain", "Unknown"),
                "action": log.get("action", "Unknown"),
                "data_type": log.get("data_type", "none"),
                "risk_hint": log.get("risk_hint", "none"),

                # Preserve generator signals if present
                "approved_app": log.get("approved_app"),
                "policy_violation": log.get("policy_violation")
            }

            normalized.append(event)

        except Exception as e:
            
            print(f"Skipping malformed log: {e}")

    return normalized

if __name__ == "__main__":
    raw_logs = load_logs()
    normalized = normalize_logs(raw_logs)
    print(f"Loaded and normalized {len(normalized)} events")

 
    
