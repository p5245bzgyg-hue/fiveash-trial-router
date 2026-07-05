def score_by_rules(profile, trial):
    """Simple matching skeleton. Returns score and explanation dict."""
    score = 0
    reasons = []

    # Age check (example)
    min_age = trial.get("min_age")
    max_age = trial.get("max_age")
    if profile.get("age") is not None and min_age and max_age:
        try:
            age = int(profile["age"])
            if age < int(min_age) or age > int(max_age):
                reasons.append({"rule": "age", "passed": False, "note": "age outside trial range"})
                return 0, reasons
            else:
                reasons.append({"rule": "age", "passed": True})
                score += 20
        except Exception:
            pass

    # Condition / keywords (placeholder)
    if any(k.lower() in " ".join(trial.get("conditions", [])).lower() for k in ["alzheimer", "dementia"]):
        score += 40
        reasons.append({"rule": "condition", "passed": True})

    # Proximity (requires geodata) - placeholder

    return score, reasons
