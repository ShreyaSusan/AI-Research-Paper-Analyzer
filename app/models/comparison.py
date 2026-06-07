from datetime import datetime
from uuid import uuid4

from sqlmodel import SQLModel, Field


class Comparison(SQLModel, table=True):
    __tablename__ = "comparisons"

    comparison_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )

    project_id: str = Field(
        foreign_key="projects.project_id"
    )

    methodology_comparison: str

    limitation_comparison: str

    future_work_comparison: str

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )