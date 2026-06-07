from sqlmodel import Session, select

from app.agents.comparison_agent import (
    ComparisonAgent
)

from app.models.batch import Batch
from app.models.paper import Paper
from app.models.paper_analysis import PaperAnalysis
from app.models.comparison import Comparison

from app.core.exceptions import (
    ComparisonNotFoundError
)


class ComparisonService:

    @staticmethod
    def generate_comparison(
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
                        "summary": analysis.summary,
                        "methodology": analysis.methodology,
                        "limitations": analysis.limitations,
                        "future_work": analysis.future_work
                    }
                )

        if not analyses_payload:
            raise ComparisonNotFoundError()

        existing = session.exec(
            select(Comparison).where(
                Comparison.project_id == project_id
            )
        ).first()

        if existing:
            return existing

        result = ComparisonAgent.compare(analyses_payload)

        comparison = Comparison(
            project_id=project_id,
            methodology_comparison=result[
                "methodology_comparison"
            ],
            limitation_comparison=result[
                "limitation_comparison"
            ],
            future_work_comparison=result[
                "future_work_comparison"
            ]
        )

        session.add(
            comparison
        )

        session.commit()

        session.refresh(
            comparison
        )

        return comparison

    @staticmethod
    def get_comparison(
        project_id: str,
        session: Session
    ):

        comparison = session.exec(
            select(Comparison).where(
                Comparison.project_id
                == project_id
            )
        ).first()

        if not comparison:
            raise ComparisonNotFoundError()

        return comparison