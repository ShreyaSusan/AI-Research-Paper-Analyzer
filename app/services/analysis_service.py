from sqlmodel import Session, select

from app.agents.paper_analysis_agent import PaperAnalysisAgent
from app.core.exceptions import AnalysisNotFoundError, DuplicateAnalysisError, PaperNotFoundError
from app.models.paper import Paper
from app.models.paper_analysis import PaperAnalysis
from app.services.pdf_service import PDFService


class AnalysisService:
    @staticmethod
    def analyze_paper(paper_id: str, session: Session) -> PaperAnalysis:
        paper = session.get(Paper, paper_id)

        if not paper:
            raise PaperNotFoundError()

        existing_analysis = session.exec(
            select(PaperAnalysis).where(PaperAnalysis.paper_id == paper_id)
        ).first()

        if existing_analysis:
            raise DuplicateAnalysisError()

        paper_text = PDFService.extract_text(paper.file_path)
        analysis = PaperAnalysisAgent.analyze(paper_text)

        analysis_record = PaperAnalysis(
            paper_id=paper_id,
            summary=analysis["summary"],
            methodology=analysis["methodology"],
            limitations=analysis["limitations"],
            future_work=analysis["future_work"],
            keywords=analysis["keywords"],
        )

        session.add(analysis_record)
        session.commit()
        session.refresh(analysis_record)

        return analysis_record

    @staticmethod
    def get_analysis(paper_id: str, session: Session) -> PaperAnalysis:
        analysis = session.exec(
            select(PaperAnalysis).where(PaperAnalysis.paper_id == paper_id)
        ).first()

        if not analysis:
            raise AnalysisNotFoundError()

        return analysis

    @staticmethod
    def analyze_batch(batch_id: str, session: Session) -> dict:
        papers = session.exec(
            select(Paper).where(Paper.batch_id == batch_id)
        ).all()

        analyzed_count = 0
        skipped_count = 0
        failed_count = 0

        for paper in papers:
            try:
                existing = session.exec(
                    select(PaperAnalysis).where(PaperAnalysis.paper_id == paper.paper_id)
                ).first()

                if existing:
                    skipped_count += 1
                    continue

                AnalysisService.analyze_paper(paper.paper_id, session)
                analyzed_count += 1

            except Exception:
                failed_count += 1

        return {
            "analyzed_count": analyzed_count,
            "skipped_count": skipped_count,
            "failed_count": failed_count,
        }