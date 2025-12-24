def recommend_fixes(issues):
    fixes = []

    for issue in issues:
        if issue == "SQL Injection":
            fixes.append("Use parameterized queries")
        if issue == "Hardcoded Credentials":
            fixes.append("Move secrets to environment variables")

    return fixes
