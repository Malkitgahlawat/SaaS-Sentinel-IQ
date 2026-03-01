import json
import random
from datetime import datetime, timedelta
import uuid


with open("users.json") as f:
    users = json.load(f)

with open("SaaSRegistry.json") as f:
    saas_registry = json.load(f)


DATA_TYPES = {
    "HR": ["resume", "employee_record"],
    "Finance": ["invoice", "financial_report"],
    "Engineering": ["source_code"],
    "Sales": ["customer_list"],
    "Marketing": ["design_asset"],
}

logs = []
start_time = datetime.now() - timedelta(days=7)

for user in users:
    for domain, saas in saas_registry.items():

        
        interaction_count = random.randint(1, 2)

        
        if user["department"] in saas["allowed_departments"]:
            interaction_count = random.randint(2, 4)

        for _ in range(interaction_count):
            timestamp = start_time + timedelta(minutes=random.randint(1, 10000))
            action = random.choice(saas["common_actions"])

            policy_violation = user["department"] not in saas["allowed_departments"]

            log = {
                "event_id": str(uuid.uuid4()),
                "timestamp": timestamp.isoformat(),
                "user_id": user["user_id"],
                "user_name": user["name"],
                "department": user["department"],
                "domain": domain,
                "saas_name": saas["saas_name"],
                "action": action,
                "approved_app": saas["approved"],
                "policy_violation": policy_violation
            }

            
            if action in ["file_upload", "file_download", "share"]:
                if saas["supports_pii"]:
                    log["data_type"] = random.choice(
                        DATA_TYPES.get(user["department"], ["document"])
                    )
                else:
                    log["data_type"] = "non_sensitive"

            
            if action == "oauth_consent":
                log["risk_hint"] = "third_party_access"

            logs.append(log)

logs.sort(key=lambda x: x["timestamp"])

with open("logs.json", "w") as f:
    json.dump(logs, f, indent=2)

print(f"Generated {len(logs)} SaaS activity logs")
