from uuid import uuid4

from sqlmodel import SQLModel, Field


class PaperChunk(SQLModel, table=True):
    __tablename__ = "paper_chunks"

    chunk_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )

    paper_id: str = Field(
        foreign_key="papers.paper_id"
    )

    chunk_text: str

    chunk_index: int