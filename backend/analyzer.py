def build_profile(code, patterns):
    risk_score = 0

    if patterns["has_infinite_loop"]:
        risk_score += 2
    if patterns["uses_delay"]:
        risk_score += 2
    if patterns["polling_pattern"]:
        risk_score += 3

    return {
        "risk_score": risk_score,
        "patterns": patterns,
        "recommendation_level": "HIGH" if risk_score > 3 else "MEDIUM"
    }


