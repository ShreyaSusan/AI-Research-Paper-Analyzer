from datetime import datetime
from typing import Optional
from uuid import uuid4

from sqlmodel import SQLModel, Field


class Project(SQLModel, table=True):
    __tablename__ = "projects"

    project_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )

    title: str
    description: Optional[str] = None

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )