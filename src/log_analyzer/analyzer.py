from collections import Counter, defaultdict
from typing import List, Dict, Any


def analyze_logs(parsed_logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Run all available analyses on parsed log entries.
    """
    return {
        "total_logs": len(parsed_logs),
        "levels": analyze_levels(parsed_logs),
        "events": analyze_events(parsed_logs),
        "financial": analyze_financials(parsed_logs),
        "users": analyze_users(parsed_logs),
        "time": analyze_time(parsed_logs),
        "fraud": analyze_fraud(parsed_logs),
    }


# --------------------------------------------------
# BASIC ANALYSES
# --------------------------------------------------

def analyze_levels(logs: List[Dict[str, Any]]) -> Dict[str, int]:
    counter = Counter()
    for log in logs:
        counter[log["level"]] += 1
    return dict(counter)


def analyze_events(logs: List[Dict[str, Any]]) -> Dict[str, int]:
    counter = Counter()
    for log in logs:
        counter[log["event"]] += 1
    return dict(counter)


# --------------------------------------------------
# FINANCIAL ANALYSES
# --------------------------------------------------

def analyze_financials(logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    total_revenue = 0.0
    revenue_per_currency = defaultdict(float)
    transaction_amounts = []

    for log in logs:
        if log["event"] == "TRANSACTION_SUCCESS" and "amount" in log:
            amount = float(log["amount"])
            currency = log.get("currency", "UNKNOWN")

            total_revenue += amount
            revenue_per_currency[currency] += amount
            transaction_amounts.append(amount)

    return {
        "total_revenue": round(total_revenue, 2),
        "revenue_per_currency": dict(revenue_per_currency),
        "average_transaction": round(
            sum(transaction_amounts) / len(transaction_amounts), 2
        ) if transaction_amounts else 0,
        "max_transaction": max(transaction_amounts) if transaction_amounts else 0,
        "transaction_count": len(transaction_amounts),
    }


# --------------------------------------------------
# USER ANALYSES
# --------------------------------------------------

def analyze_users(logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    revenue_per_user = defaultdict(float)
    errors_per_user = Counter()

    for log in logs:
        user_id = log.get("user_id")
        if user_id is None:
            continue

        if log["event"] == "TRANSACTION_SUCCESS":
            revenue_per_user[user_id] += log.get("amount", 0)

        if log["level"] == "ERROR":
            errors_per_user[user_id] += 1

    top_users_by_revenue = sorted(
        revenue_per_user.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]

    return {
        "top_users_by_revenue": top_users_by_revenue,
        "users_with_most_errors": errors_per_user.most_common(5),
        "unique_users": len(set(revenue_per_user.keys()) | set(errors_per_user.keys())),
    }


# --------------------------------------------------
# TIME ANALYSES
# --------------------------------------------------

def analyze_time(logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    logs_per_hour = Counter()

    for log in logs:
        hour = log["timestamp"].hour
        logs_per_hour[hour] += 1

    busiest = logs_per_hour.most_common(1)

    return {
        "logs_per_hour": dict(logs_per_hour),
        "busiest_hour": busiest[0] if busiest else None,
    }


# --------------------------------------------------
# FRAUD / RISK ANALYSES
# --------------------------------------------------

def analyze_fraud(logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    fraud_events = 0
    risk_scores = []
    users_flagged = Counter()

    for log in logs:
        if log["event"] == "FRAUD_DETECTED":
            fraud_events += 1

            risk = log.get("risk_score")
            if risk is not None:
                risk_scores.append(float(risk))

            user_id = log.get("user_id")
            if user_id is not None:
                users_flagged[user_id] += 1

    return {
        "fraud_events": fraud_events,
        "average_risk_score": round(
            sum(risk_scores) / len(risk_scores), 2
        ) if risk_scores else 0,
        "highest_risk_score": max(risk_scores) if risk_scores else 0,
        "most_flagged_users": users_flagged.most_common(5),
    }