from flask import Flask, render_template, jsonify, redirect, url_for, session
from Ingestion.LogParser import load_logs, normalize_logs
from Enrichment.saasMapper import load_registry, enrich_logs
from RiskScoring.RiskEngine import score_logs
from Aggregation.Aggregator import (
    agByDept,
    agBySaas,
    agByUser,
    agRiskTrendByDay,
    agTopRiskyUsers,
)
from Compliance.compliance_engine import tag_compliance

app = Flask(__name__)
app.secret_key = "demo_sso_secret"


def classify_risk(score):
    if score >= 8:
        return "HIGH"
    elif score >= 5:
        return "MEDIUM"
    return "LOW"


def build_pipeline():
    raw = load_logs()
    normalized = normalize_logs(raw)
    registry = load_registry()
    enriched = enrich_logs(normalized, registry)
    scored = score_logs(enriched)

    for e in scored:
        e["risk_level"] = classify_risk(e["risk_score"])

    return tag_compliance(scored)


@app.route("/login")
def login():
    session["user"] = {"email": "security.admin@company.com", "role": "admin"}
    return redirect(url_for("dashboard"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    scored = build_pipeline()

    return render_template(
        "dashboard.html",
        total_events=len(scored),
        high_risk_events=sum(1 for e in scored if e["risk_level"] == "HIGH"),
        shadow_events=sum(1 for e in scored if e.get("shadow_saas")),
        dept_summary=agByDept(scored),
        saas_summary=agBySaas(scored),
        user_summary=agByUser(scored),
        top_users=agTopRiskyUsers(scored),
        risk_trends=agRiskTrendByDay(scored),
        top_risky=sorted(scored, key=lambda x: x["risk_score"], reverse=True)[:10],
    )

@app.route("/api/summary")
def api_summary():
    scored = build_pipeline()
    return jsonify({
        "departments": agByDept(scored),
        "saas": agBySaas(scored),
        "top_users": agTopRiskyUsers(scored),
        "risk_trends": agRiskTrendByDay(scored),
    })


@app.route("/api/highriskevents")
def api_high_risk_events():
    scored = build_pipeline()
    return jsonify([e for e in scored if e["risk_score"] >= 8][:20])


if __name__ == "__main__":
    app.run(debug=True)
