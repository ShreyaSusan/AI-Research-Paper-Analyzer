from datetime import datetime
from uuid import uuid4

from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import JSONB
from sqlmodel import SQLModel, Field


class PaperAnalysis(SQLModel, table=True):
    __tablename__ = "paper_analyses"

    analysis_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )

    paper_id: str = Field(
        foreign_key="papers.paper_id"
    )

    summary: str

    methodology: str

    limitations: list[str] = Field(
        sa_column=Column(JSONB)
    )

    future_work: list[str] = Field(
        sa_column=Column(JSONB)
    )

    keywords: list[str] = Field(
        sa_column=Column(JSONB)
    )

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )
    