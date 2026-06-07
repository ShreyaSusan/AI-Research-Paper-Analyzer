from sqlmodel import SQLModel
from pydantic import BaseModel


class PaperAnalysisOutput(BaseModel):
    summary: str
    methodology: str
    limitations: list[str]
    future_work: list[str]
    keywords: list[str]


class AnalysisRead(SQLModel):
    analysis_id: str
    paper_id: str

    summary: str
    methodology: str

    limitations: list[str]
    future_work: list[str]
    keywords: list[str]


class AnalysisResponse(SQLModel):
    analyzed_count: int
    skipped_count: int
    failed_count: int