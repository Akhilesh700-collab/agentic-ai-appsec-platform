def generate_threat_model(app_description):
    threats = []

    if "database" in app_description.lower():
        threats.append("SQL Injection")

    if "authentication" in app_description.lower():
        threats.append("Broken Authentication")

    return threats
