
MAX_RISK_SCORE = 10

WEIGHTS = {
    "shadow_saas": 2,
    "policy_violation": 2,
    "sensitive_data": 2,
    "oauth_risk": 2,
    "high_risk_action": 1,
}

HIGH_RISK_ACTIONS = {"file_upload", "file_download", "share"}
SENSITIVE_DATA_TYPES = {
    "resume",
    "employee_record",
    "invoice",
    "financial_report",
    "customer_list",
    "source_code",
}


def calculate_risk(event: dict) -> int:

    risk = 0


    vendor_risk = event.get("vendor_risk", 3)
    risk += max(1, min(vendor_risk, 5))  # clamp 1–5

 
    if event.get("shadow_saas"):
        risk += WEIGHTS["shadow_saas"]


    if event.get("policy_violation"):
        risk += WEIGHTS["policy_violation"]

 
    if (
        event.get("supports_pii")
        and event.get("data_type") in SENSITIVE_DATA_TYPES
    ):
        risk += WEIGHTS["sensitive_data"]


    if event.get("action") == "oauth_consent" or event.get("risk_hint") == "third_party_access":
        risk += WEIGHTS["oauth_risk"]


    if event.get("action") in HIGH_RISK_ACTIONS:
        risk += WEIGHTS["high_risk_action"]

    return min(risk, MAX_RISK_SCORE)


def score_logs(enriched_logs: list[dict]) -> list[dict]:
    for event in enriched_logs:
        event["risk_score"] = calculate_risk(event)
    return enriched_logs


if __name__ == "__main__":
    from Ingestion.LogParser import load_logs, normalize_logs
    from Enrichment.saasMapper import load_registry, enrich_logs

    raw = load_logs()
    normalized = normalize_logs(raw)
    registry = load_registry()
    enriched = enrich_logs(normalized, registry)

    scored = score_logs(enriched)
    print(scored[:3])
