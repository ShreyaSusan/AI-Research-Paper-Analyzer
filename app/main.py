from fastapi import FastAPI
from app.core.database import create_db_and_tables
from app.core.handlers import register_exception_handlers
from app.core.telemetry import setup_telemetry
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
import time
import logging

app = FastAPI(
    title="AI Research Gap Analyzer"
)

setup_telemetry(app)


logger = logging.getLogger(
    "research-gap-analyzer"
)


@app.middleware("http")
async def request_logger(
    request,
    call_next
):

    start = time.time()

    logger.info(
        f"Started "
        f"{request.method} "
        f"{request.url.path}"
    )

    response = await call_next(
        request
    )

    duration = round(
        (time.time() - start) * 1000,
        2
    )

    logger.info(
        f"Completed "
        f"{request.method} "
        f"{request.url.path} "
        f"Status={response.status_code} "
        f"Duration={duration}ms"
    )

    return response

app.include_router(project_router)
app.include_router(batch_router)
app.include_router(paper_router)
app.include_router(gap_router)

register_exception_handlers(app)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", response_class=HTMLResponse)
def root():
    static_file_path = os.path.join("app", "static", "index.html")
    if os.path.exists(static_file_path):
        with open(static_file_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    return HTMLResponse(content="<h1>ResearchIntel UI Not Found</h1>", status_code=404)

