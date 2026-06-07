from datetime import datetime
from uuid import uuid4

from sqlmodel import SQLModel, Field


class ResearchGap(SQLModel, table=True):
    __tablename__ = "research_gaps"

    gap_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )

    project_id: str = Field(
        foreign_key="projects.project_id"
    )

    title: str

    description: str

    supporting_paper_count: int = 0

    explanation: str | None = None

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )
    