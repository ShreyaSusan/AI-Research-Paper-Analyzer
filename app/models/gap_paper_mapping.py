from uuid import uuid4

from sqlmodel import SQLModel, Field


class GapPaperMapping(SQLModel, table=True):
    __tablename__ = "gap_paper_mappings"

    mapping_id: str = Field(
        default_factory=lambda: str(uuid4()),
        primary_key=True
    )

    gap_id: str = Field(
        foreign_key="research_gaps.gap_id"
    )

    paper_id: str = Field(
        foreign_key="papers.paper_id"
    )