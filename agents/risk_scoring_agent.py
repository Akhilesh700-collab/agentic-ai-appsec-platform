def calculate_risk(threats, vulnerabilities):
    total = len(threats) + len(vulnerabilities)

    if total >= 3:
        return "High"
    elif total == 2:
        return "Medium"
    else:
        return "Low"
