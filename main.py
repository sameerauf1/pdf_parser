from fastapi import FastAPI, UploadFile, File
from utils.sanitizer import log_request
from extract_controls import extract_controls
import json

app = FastAPI(title="RiskAssist Assessment API")

_health_calls = 0

@app.get("/health")
def health():
    global _health_calls
    _health_calls += 1
    return {"status": "healthy", "calls": _health_calls}

@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    # Insecure logging of filename and content-type. The sanitizer currently logs payloads unsafely.
    log_request({ "filename": file.filename, "content_type": file.content_type })
    # Stubbed success response; candidate will implement real parsing in extract_controls.py
    response =  extract_controls()
    print("response", response)
    return {"status": "ok", "controls_extracted": 3}
