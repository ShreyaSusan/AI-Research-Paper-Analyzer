from sqlmodel import SQLModel


class ProjectStatsRead(SQLModel):

    batch_count: int

    paper_count: int

    analysis_count: int

    gap_count: int

    comparison_generated: bool