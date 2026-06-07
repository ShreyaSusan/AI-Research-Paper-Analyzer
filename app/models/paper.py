from datetime import datetime
from uuid import uuid4

from sqlmodel import SQLModel, Field


class Paper(SQLModel, table=True):
    __tablename__ = "papers"

    paper_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )

    batch_id: str = Field(
        foreign_key="batches.batch_id"
    )

    title: str

    file_path: str

    uploaded_at: datetime = Field(
        default_factory=datetime.utcnow
    )