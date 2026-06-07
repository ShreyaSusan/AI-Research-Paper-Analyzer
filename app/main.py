from fastapi import FastAPI
from app.core.database import create_db_and_tables
from app.core.handlers import register_exception_handlers
from app.models.project import Project
from app.models.batch import Batch
from app.models.paper import Paper
from app.models.paper_chunk import PaperChunk
from app.models.paper_analysis import PaperAnalysis
from app.models.comparison import Comparison
from app.models.research_gap import ResearchGap
from app.models.gap_paper_mapping import GapPaperMapping

from app.routers.project_router import router as project_router
from app.routers.batch_router import router as batch_router
from app.routers.paper_router import router as paper_router
from app.routers.gap_router import (
    router as gap_router
)

app = FastAPI(
    title="AI Research Gap Analyzer"
)

app.include_router(project_router)
app.include_router(batch_router)
app.include_router(paper_router)
app.include_router(gap_router)

register_exception_handlers(app)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def root():
    return {
        "message": "AI Research Gap Analyzer Running"
    }