from datetime import datetime
from uuid import uuid4

from sqlmodel import SQLModel, Field


class Batch(SQLModel, table=True):
    __tablename__ = "batches"

    batch_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )

    project_id: str = Field(
        foreign_key="projects.project_id"
    )

    batch_name: str

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )