from sqlmodel import Session

from app.services.gap_evidence_service import (
    GapEvidenceService
)


class GapEvidenceTool:

    @staticmethod
    def get_evidence(
        gap_id: str,
        session: Session
    ):

        return GapEvidenceService.get_gap_evidence(
            gap_id,
            session
        )