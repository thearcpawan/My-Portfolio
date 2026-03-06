from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Pawandeep Singh — Portfolio")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# ── Data Models ──────────────────────────────────────────────
class Skill(BaseModel):
    icon: str
    title: str
    tags: List[dict]

class Project(BaseModel):
    status: str
    title: str
    desc: str
    stack: List[str]

class JourneyStep(BaseModel):
    phase: str
    title: str
    desc: str
    current: bool = False


# ── Portfolio Data ────────────────────────────────────────────
SKILLS: List[Skill] = [
    Skill(icon="🐍", title="Languages", tags=[
        {"label": "Python", "type": "core"},
        {"label": "SQL", "type": "familiar"},
        {"label": "Bash", "type": "familiar"},
    ]),
    Skill(icon="🤖", title="AI / ML", tags=[
        {"label": "Machine Learning", "type": "core"},
        {"label": "Deep Learning", "type": "core"},
        {"label": "NLP", "type": "exploring"},
        {"label": "LLMs", "type": "exploring"},
    ]),
    Skill(icon="🔍", title="RAG Ecosystem", tags=[
        {"label": "LangChain", "type": "exploring"},
        {"label": "LlamaIndex", "type": "exploring"},
        {"label": "ChromaDB", "type": "exploring"},
        {"label": "Pinecone", "type": "exploring"},
    ]),
    Skill(icon="📦", title="Libraries", tags=[
        {"label": "NumPy", "type": "familiar"},
        {"label": "Pandas", "type": "familiar"},
        {"label": "Scikit-learn", "type": "familiar"},
        {"label": "PyTorch", "type": "exploring"},
    ]),
    Skill(icon="🛠️", title="Dev Tools", tags=[
        {"label": "Git / GitHub", "type": "familiar"},
        {"label": "Jupyter", "type": "familiar"},
        {"label": "VS Code", "type": "familiar"},
        {"label": "Docker", "type": "exploring"},
    ]),
    Skill(icon="☁️", title="Cloud & APIs", tags=[
        {"label": "OpenAI API", "type": "exploring"},
        {"label": "HuggingFace", "type": "exploring"},
        {"label": "FastAPI", "type": "core"},
    ]),
]

JOURNEY: List[JourneyStep] = [
    JourneyStep(phase="Foundation", title="Python Fundamentals 🐍",
        desc="Began the journey mastering Python — OOP, data structures, file I/O, and writing clean, production-ready code."),
    JourneyStep(phase="AI / ML Basics", title="Machine Learning at AUAS 🤖",
        desc="Enrolled at Amsterdam University of Applied Sciences. Studying ML algorithms, model training, and data pipelines."),
    JourneyStep(phase="NOW — Active", title="Advanced RAG Systems ⚡",
        desc="Deep-diving into Retrieval-Augmented Generation — vector DBs, semantic search, and end-to-end LLM pipelines.", current=True),
    JourneyStep(phase="Next Target", title="Production AI Systems 🌐",
        desc="Goal: Deploy scalable, cloud-ready RAG systems and multi-agent AI architectures at enterprise scale."),
]

PROJECTS: List[Project] = [
    Project(status="active", title="Python AI Experiments",
        desc="A growing collection of notebooks exploring ML concepts — data pipelines, model training, and evaluation loops.",
        stack=["Python", "Jupyter", "scikit-learn", "Pandas"]),
    Project(status="active", title="RAG Document Q&A System",
        desc="A question-answering system that ingests documents and answers queries using vector embeddings + LLM.",
        stack=["LangChain", "ChromaDB", "OpenAI API", "FastAPI"]),
    Project(status="planned", title="Multi-Source RAG Pipeline",
        desc="Production-grade RAG connecting PDFs, web, and databases with intelligent routing and re-ranking.",
        stack=["LlamaIndex", "Pinecone", "FastAPI", "Docker"]),
    Project(status="planned", title="Autonomous AI Agent",
        desc="An agent system using RAG as its memory layer — capable of multi-step reasoning and task execution.",
        stack=["LangGraph", "OpenAI", "Python", "Vector DB"]),
]


# ── Routes ────────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "name": "Pawandeep Singh",
        "role": "AI/ML Student & RAG Systems Builder",
        "location": "Amsterdam, Netherlands",
        "university": "Amsterdam University of Applied Sciences",
        "linkedin": "https://www.linkedin.com/in/pawandeep-singh-1835763b5/",
        "github": "https://github.com/thearcpawan",
        "email": "Thepawandeepsingh4@gmail.com",
        "skills": SKILLS,
        "journey": JOURNEY,
        "projects": PROJECTS,
    })

# ── API endpoints (bonus — for future dynamic features) ───────
@app.get("/api/skills")
async def get_skills():
    return {"skills": [s.dict() for s in SKILLS]}

@app.get("/api/projects")
async def get_projects():
    return {"projects": [p.dict() for p in PROJECTS]}

@app.get("/api/journey")
async def get_journey():
    return {"journey": [j.dict() for j in JOURNEY]}
