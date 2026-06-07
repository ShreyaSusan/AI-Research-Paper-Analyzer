from sqlmodel import SQLModel


class ComparisonRead(SQLModel):

    comparison_id: str

    project_id: str

    methodology_comparison: str

    limitation_comparison: str

    future_work_comparison: str