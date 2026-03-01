from collections import defaultdict

def _avg(total, count):
    return round(total / count, 2) if count else 0.0


def agByDept(scored_logs):
    summary = defaultdict(lambda: {"total_risk": 0, "event_count": 0})

    for e in scored_logs:
        dept = e.get("department", "UNKNOWN")
        summary[dept]["total_risk"] += e.get("risk_score", 0)
        summary[dept]["event_count"] += 1

    return {
        dept: {
            **stats,
            "avg_risk": _avg(stats["total_risk"], stats["event_count"]),
        }
        for dept, stats in summary.items()
    }


def agBySaas(scored_logs):
    summary = defaultdict(lambda: {"total_risk": 0, "event_count": 0})

    for e in scored_logs:
        saas = e.get("saas_name", "UNKNOWN")
        summary[saas]["total_risk"] += e.get("risk_score", 0)
        summary[saas]["event_count"] += 1

    return {
        saas: {
            **stats,
            "avg_risk": _avg(stats["total_risk"], stats["event_count"]),
        }
        for saas, stats in summary.items()
    }


def agByUser(scored_logs):
    summary = defaultdict(lambda: {"total_risk": 0, "event_count": 0})

    for e in scored_logs:
        user = e.get("user_id", "UNKNOWN")
        summary[user]["total_risk"] += e.get("risk_score", 0)
        summary[user]["event_count"] += 1

    return {
        user: {
            **stats,
            "avg_risk": _avg(stats["total_risk"], stats["event_count"]),
        }
        for user, stats in summary.items()
    }


def agRiskTrendByDay(scored_logs):
    trend = defaultdict(lambda: {"total_risk": 0, "event_count": 0})

    for e in scored_logs:
        day = e["timestamp"].date().isoformat()
        trend[day]["total_risk"] += e["risk_score"]
        trend[day]["event_count"] += 1

    return {
        day: {
            "avg_risk": _avg(v["total_risk"], v["event_count"]),
            "events": v["event_count"],
        }
        for day, v in sorted(trend.items())
    }

def agTopRiskyUsers(scored_logs, limit=5):
    users = defaultdict(lambda: {"total_risk": 0, "events": 0})

    for e in scored_logs:
        uid = e.get("user_id")
        users[uid]["total_risk"] += e["risk_score"]
        users[uid]["events"] += 1

    ranked = sorted(
        users.items(), key=lambda x: x[1]["total_risk"], reverse=True
    )

    return [
        {
            "user_id": u,
            "total_risk": stats["total_risk"],
            "events": stats["events"],
            "avg_risk": _avg(stats["total_risk"], stats["events"]),
        }
        for u, stats in ranked[:limit]
    ]


