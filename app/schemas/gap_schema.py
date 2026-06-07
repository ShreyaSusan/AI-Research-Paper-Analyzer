from sqlmodel import SQLModel


class GapRead(SQLModel):
    gap_id: str
    project_id: str

    title: str
    description: str

    supporting_paper_count: int

    explanation: str | None = None
    