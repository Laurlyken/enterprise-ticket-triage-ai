from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.schemas import TicketRequest, TriageResponse
from app.service import triage_ticket

app = FastAPI(title="Ticket Triage Multi-Agent", version="0.2.0")
ui_dir = Path(__file__).parent / "ui"
app.mount("/static", StaticFiles(directory=ui_dir), name="static")


@app.get("/")
def home():
    return FileResponse(ui_dir / "index.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/triage", response_model=TriageResponse)
async def triage(request: TicketRequest):
    result = await triage_ticket(request.model_dump())
    return {"result": result.get("final_response", {}), "step_log": result.get("step_log", [])}
