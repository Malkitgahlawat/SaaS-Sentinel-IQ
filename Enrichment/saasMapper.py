import json
from copy import deepcopy

def load_registry(file_path="SaaSRegistry.json"):
    with open(file_path) as f:
        return json.load(f)

def enrich_event(event, registry):
    enriched = deepcopy(event)

    domain = enriched.get("domain")
    saas_info = registry.get(domain)

    if not saas_info:
        saas_info = {
            "saas_name": "Unknown",
            "category": "Unknown",
            "approved": False,
            "vendor_risk": 5,
            "supports_pii": False,
            "allowed_departments": []
        }

    enriched.update({
        "saas_name": saas_info["saas_name"],
        "category": saas_info["category"],
        "approved": saas_info["approved"],
        "vendor_risk": saas_info["vendor_risk"],
        "supports_pii": saas_info["supports_pii"],
        "allowed_departments": saas_info["allowed_departments"]
    })

    
    enriched["shadow_saas"] = (
        not saas_info["approved"] or
        enriched["department"] not in saas_info["allowed_departments"]
    )


    if enriched.get("policy_violation") is None:
        enriched["policy_violation"] = (
            enriched["department"] not in saas_info["allowed_departments"]
        )

    return enriched

def enrich_logs(normalized_logs, registry):
    return [enrich_event(event, registry) for event in normalized_logs]

if __name__ == "__main__":
    from Ingestion.LogParser import load_logs, normalize_logs

    raw_logs = load_logs()
    normalized = normalize_logs(raw_logs)
    registry = load_registry()

    enriched_logs = enrich_logs(normalized, registry)
    print(f"Enriched {len(enriched_logs)} events")
