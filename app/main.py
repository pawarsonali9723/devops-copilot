from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from app.agents.log_parser import parse_logs
from app.agents.anomaly_detector import detect_anomalies
from app.agents.root_cause import analyze_root_cause
from app.agents.fix_recommender import recommend_fixes

app = FastAPI(title="DevOps Copilot", description="AI-powered DevOps incident analyzer")

templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/analyze-incident", response_class=HTMLResponse)
async def analyze_incident(request: Request, logs: str = Form(...)):
    log_result     = parse_logs(logs)
    anomaly_result = detect_anomalies(logs)
    rca_result     = analyze_root_cause(logs)
    fix_result     = recommend_fixes(logs)

    return templates.TemplateResponse("index.html", {
        "request": request,
        "logs": logs,
        "log_result": log_result,
        "anomaly_result": anomaly_result,
        "rca_result": rca_result,
        "fix_result": fix_result,
    })

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "DevOps Copilot"}