from sqlmodel import SQLModel


class PaperRead(SQLModel):
    paper_id: str
    batch_id: str
    title: str
    file_path: str