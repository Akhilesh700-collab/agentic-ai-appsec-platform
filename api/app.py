from fastapi import FastAPI
from orchestrator.agent_controller import run_security_pipeline

app = FastAPI()

@app.post("/scan")
def scan(app_description: str, code: str):
    return run_security_pipeline(app_description, code)
