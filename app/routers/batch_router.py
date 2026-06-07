from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import status

from sqlmodel import Session

from app.core.database import get_session

from app.schemas.batch_schema import (
    BatchCreate,
    BatchUpdate,
    BatchRead
)

from app.services.batch_service import (
    BatchService
)
from app.services.analysis_service import (
    AnalysisService
)

from app.schemas.analysis_schema import (
    AnalysisResponse
)
from app.services.paper_service import (
    PaperService
)

from app.schemas.paper_schema import (
    PaperRead
)

router = APIRouter(
    prefix="/batches",
    tags=["Batches"]
)

@router.get(
    "/{batch_id}/papers",
    response_model=list[PaperRead]
)
def get_batch_papers(
    batch_id: str,
    session: Session = Depends(
        get_session
    )
):

    return PaperService.get_batch_papers(
        batch_id,
        session
    )

@router.post(
    "",
    response_model=BatchRead,
    status_code=status.HTTP_201_CREATED
)
def create_batch(
    batch_data: BatchCreate,
    session: Session = Depends(get_session)
):
    return BatchService.create_batch(
        session,
        batch_data
    )


@router.get(
    "",
    response_model=List[BatchRead]
)
def get_all_batches(
    session: Session = Depends(get_session)
):
    return BatchService.get_all_batches(
        session
    )


@router.get(
    "/{batch_id}",
    response_model=BatchRead
)
def get_batch(
    batch_id: str,
    session: Session = Depends(get_session)
):
    return BatchService.get_batch_by_id(
        session,
        batch_id
    )


@router.put(
    "/{batch_id}",
    response_model=BatchRead
)
def update_batch(
    batch_id: str,
    batch_data: BatchUpdate,
    session: Session = Depends(get_session)
):
    return BatchService.update_batch(
        session,
        batch_id,
        batch_data
    )


@router.delete(
    "/{batch_id}"
)
def delete_batch(
    batch_id: str,
    session: Session = Depends(get_session)
):
    return BatchService.delete_batch(
        session,
        batch_id
    )
@router.post(
    "/{batch_id}/analyze",
    response_model=AnalysisResponse
)
def analyze_batch(
    batch_id: str,
    session: Session = Depends(
        get_session
    )
):

    return AnalysisService.analyze_batch(
        batch_id,
        session
    )