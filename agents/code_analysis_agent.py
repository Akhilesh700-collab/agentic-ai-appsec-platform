def analyze_code(code_snippet):
    vulnerabilities = []

    if "execute(" in code_snippet:
        vulnerabilities.append("Command Injection")

    if "password =" in code_snippet:
        vulnerabilities.append("Hardcoded Credentials")

    return vulnerabilities
