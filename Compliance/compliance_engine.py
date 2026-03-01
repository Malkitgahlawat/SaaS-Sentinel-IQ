def evaluate_compliance(event):
    flags = []

    if event.get("supports_pii") and event.get("shadow_saas"):
        flags.append("GDPR")


    if event.get("policy_violation") and event.get("risk_score", 0) >= 7:
        flags.append("SOC2")

    return flags


def tag_compliance(scored_logs):
    for e in scored_logs:
        e["compliance_flags"] = evaluate_compliance(e)
    return scored_logs
