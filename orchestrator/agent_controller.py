from agents.threat_model_agent import generate_threat_model
from agents.code_analysis_agent import analyze_code
from agents.risk_scoring_agent import calculate_risk
from agents.fix_recommendation_agent import recommend_fixes

def run_security_pipeline(app_description, code):
    threats = generate_threat_model(app_description)
    vulnerabilities = analyze_code(code)
    risk = calculate_risk(threats, vulnerabilities)
    fixes = recommend_fixes(threats + vulnerabilities)

    return {
        "Threats": threats,
        "Vulnerabilities": vulnerabilities,
        "Risk Level": risk,
        "Recommendations": fixes
    }
