from sqlmodel import Session, select

from app.models.batch import Batch
from app.models.paper import Paper
from app.models.paper_analysis import PaperAnalysis
from app.models.research_gap import ResearchGap
from app.models.comparison import Comparison


class ProjectStatsService:

    @staticmethod
    def get_stats(
        project_id: str,
        session: Session
    ):

        batches = session.exec(
            select(Batch).where(
                Batch.project_id == project_id
            )
        ).all()

        batch_count = len(
            batches
        )

        paper_count = 0

        analysis_count = 0

        for batch in batches:

            papers = session.exec(
                select(Paper).where(
                    Paper.batch_id == batch.batch_id
                )
            ).all()

            paper_count += len(
                papers
            )

            for paper in papers:

                analysis = session.exec(
                    select(PaperAnalysis).where(
                        PaperAnalysis.paper_id
                        == paper.paper_id
                    )
                ).first()

                if analysis:
                    analysis_count += 1

        gap_count = len(
            session.exec(
                select(ResearchGap).where(
                    ResearchGap.project_id
                    == project_id
                )
            ).all()
        )

        comparison_generated = (
            session.exec(
                select(Comparison).where(
                    Comparison.project_id
                    == project_id
                )
            ).first()
            is not None
        )

        return {
            "batch_count": batch_count,
            "paper_count": paper_count,
            "analysis_count": analysis_count,
            "gap_count": gap_count,
            "comparison_generated": comparison_generated
        }