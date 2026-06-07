from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.core.database import get_session

from app.services.gap_evidence_service import (
    GapEvidenceService
)

from app.schemas.gap_evidence_schema import (
    GapEvidenceRead
)

router = APIRouter(
    prefix="/gaps",
    tags=["Gaps"]
)


@router.get(
    "/{gap_id}/evidence",
    response_model=GapEvidenceRead
)
def get_gap_evidence(
    gap_id: str,
    session: Session = Depends(
        get_session
    )
):

    return GapEvidenceService.get_gap_evidence(
        gap_id,
        session
    )