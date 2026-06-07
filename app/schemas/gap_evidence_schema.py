from sqlmodel import SQLModel


class EvidencePaper(SQLModel):
    paper_id: str
    title: str
    evidence_chunks: list[str]


class GapEvidenceRead(SQLModel):
    gap_id: str
    title: str
    description: str
    explanation: str
    supporting_papers: list[EvidencePaper]
    