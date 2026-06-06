from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.agents.android import AndroidAgent
from app.agents.memory import MemoryAgent
from app.agents.orchestrator import Orchestrator
from app.agents.planner import PlannerAgent
from app.agents.research import ResearchAgent


app = FastAPI(title="AstraOS Lite API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

memory_agent = MemoryAgent()
research_agent = ResearchAgent()
planner_agent = PlannerAgent()
android_agent = AndroidAgent()
orchestrator = Orchestrator()


class IntentRequest(BaseModel):
    intent: str


class QueryRequest(BaseModel):
    query: str


class GoalRequest(BaseModel):
    goal: str


class AndroidRequest(BaseModel):
    action: str
    target: str | None = None


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "name": "AstraOS Lite", "vision": "Human -> Intent -> Task"}


@app.post("/intent")
async def handle_intent(request: IntentRequest) -> dict:
    return await orchestrator.route(request.intent)


@app.post("/memory/upload")
async def upload_pdf(file: UploadFile = File(...)) -> dict:
    if not file.filename.lower().endswith(".pdf"):
        return {"status": "error", "message": "Only PDF uploads are supported for the MVP."}
    destination = UPLOAD_DIR / f"{uuid4()}-{file.filename}"
    destination.write_bytes(await file.read())
    result = memory_agent.ingest_pdf(destination, file.filename)
    return {"status": "ok", **result}


@app.post("/memory/query")
async def query_memory(request: QueryRequest) -> dict:
    return await memory_agent.answer(request.query)


@app.post("/research")
async def research(request: QueryRequest) -> dict:
    return await research_agent.run(request.query)


@app.post("/planner")
async def plan(request: GoalRequest) -> dict:
    return await planner_agent.run(request.goal)


@app.post("/android")
async def android(request: AndroidRequest) -> dict:
    return await android_agent.run(request.action, request.target)
