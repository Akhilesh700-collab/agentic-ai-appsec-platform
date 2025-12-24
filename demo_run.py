from orchestrator.agent_controller import run_security_pipeline

app_info = "Web app with authentication and database"
sample_code = "password = 'admin123'"

result = run_security_pipeline(app_info, sample_code)

print("\nAI SECURITY REPORT")
print(result)
