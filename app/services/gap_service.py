from sqlmodel import Session, select

from app.agents.gap_agent import GapAgent

from app.models.batch import Batch
from app.models.paper import Paper
from app.models.paper_analysis import PaperAnalysis
from app.models.research_gap import ResearchGap
from app.models.gap_paper_mapping import GapPaperMapping
import logging

logger = logging.getLogger(__name__)

class GapService:

    @staticmethod
    def generate_gaps(
        project_id: str,
        session: Session
    ):

        batches = session.exec(
            select(Batch).where(
                Batch.project_id == project_id
            )
        ).all()

        analyses_payload = []

        for batch in batches:

            papers = session.exec(
                select(Paper).where(
                    Paper.batch_id == batch.batch_id
                )
            ).all()

            for paper in papers:

                analysis = session.exec(
                    select(PaperAnalysis).where(
                        PaperAnalysis.paper_id
                        == paper.paper_id
                    )
                ).first()

                if not analysis:
                    continue

                analyses_payload.append(
                    {
                        "paper_id": paper.paper_id,
                        "summary": analysis.summary,
                        "methodology": analysis.methodology,
                        "limitations": analysis.limitations,
                        "future_work": analysis.future_work
                    }
                )

        # Delete existing gaps and mappings
        existing_gaps = session.exec(
            select(ResearchGap).where(
                ResearchGap.project_id == project_id
            )
        ).all()

        for gap in existing_gaps:

            mappings = session.exec(
                select(GapPaperMapping).where(
                    GapPaperMapping.gap_id == gap.gap_id
                )
            ).all()

            for mapping in mappings:
                session.delete(mapping)

            session.delete(gap)

        session.commit()

        generated_gaps = GapAgent.generate_gaps(
            analyses_payload
        )

        saved_gaps = []

        for gap in generated_gaps:

            gap_record = ResearchGap(
                project_id=project_id,
                title=gap["title"],
                description=gap["description"],
                explanation=gap["explanation"],
                supporting_paper_count=len(
                    gap["supporting_papers"]
                )
            )

            session.add(gap_record)

            session.commit()

            session.refresh(gap_record)

            for paper_id in gap[
                "supporting_papers"
            ]:

                mapping = GapPaperMapping(
                    gap_id=gap_record.gap_id,
                    paper_id=paper_id
                )

                session.add(mapping)

            session.commit()

            saved_gaps.append(
                gap_record
            )
        logger.info("Research gaps generated")

        return [
            {
                "gap_id": gap.gap_id,
                "project_id": gap.project_id,
                "title": gap.title,
                "description": gap.description,
                "supporting_paper_count": gap.supporting_paper_count,
                "explanation": gap.explanation
            }
            for gap in saved_gaps
        ]
    

    @staticmethod
    def get_project_gaps(
        project_id: str,
        session: Session
    ):

        gaps = session.exec(
            select(ResearchGap).where(
                ResearchGap.project_id == project_id
            )
        ).all()

        return gaps