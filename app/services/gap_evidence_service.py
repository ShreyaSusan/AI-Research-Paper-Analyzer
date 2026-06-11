from fastapi import logger
from sqlmodel import Session, select

from app.agents.gap_evidence_agent import (
    GapEvidenceAgent
)

from app.models.research_gap import ResearchGap
from app.models.gap_paper_mapping import GapPaperMapping
from app.models.paper import Paper
from app.models.paper_chunk import PaperChunk

from app.core.exceptions import (
    GapNotFoundError
)
import logging
logger = logging.getLogger(__name__)

class GapEvidenceService:

    @staticmethod
    def get_gap_evidence(
        gap_id: str,
        session: Session
    ):

        gap = session.get(
            ResearchGap,
            gap_id
        )

        if not gap:
            raise GapNotFoundError()

        mappings = session.exec(
            select(GapPaperMapping).where(
                GapPaperMapping.gap_id == gap_id
            )
        ).all()

        supporting_papers = []

        llm_evidence = []

        for mapping in mappings:

            paper = session.get(
                Paper,
                mapping.paper_id
            )

            chunks = session.exec(
                select(PaperChunk)
                .where(
                    PaperChunk.paper_id
                    == mapping.paper_id
                )
                .order_by(
                    PaperChunk.chunk_index
                )
            ).all()

            chunk_texts = [
                chunk.chunk_text
                for chunk in chunks[:5]
            ]

            supporting_papers.append(
                {
                    "paper_id": paper.paper_id,
                    "title": paper.title,
                    "evidence_chunks": chunk_texts
                }
            )

            llm_evidence.append(
                {
                    "paper_title": paper.title,
                    "chunks": chunk_texts
                }
            )

        explanation = (
            GapEvidenceAgent.explain(
                gap.title,
                gap.description,
                llm_evidence
            )
        )
        logger.info("Gap evidence generated")
        return {
            "gap_id": gap.gap_id,
            "title": gap.title,
            "description": gap.description,
            "explanation": explanation,
            "supporting_papers": supporting_papers
        }
    