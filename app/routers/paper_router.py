from typing import List
from fastapi.responses import FileResponse
from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    status,
)

from sqlmodel import Session

from app.core.database import (
    get_session
)

from app.schemas.paper_schema import (
    PaperRead
)

from app.services.paper_service import (
    PaperService
)
from app.services.analysis_service import (
    AnalysisService
)

from app.schemas.analysis_schema import (
    AnalysisRead
)
from app.services.batch_service import (
    BatchService
)

from app.schemas.batch_schema import (
    BatchRead
)

router = APIRouter(
    prefix="/papers",
    tags=["Papers"]
)


@router.get(
    "/{paper_id}/analysis",
    response_model=AnalysisRead
)
def get_analysis(
    paper_id: str,
    session: Session = Depends(
        get_session
    )
):

    return AnalysisService.get_analysis(
        paper_id,
        session
    )


@router.post(
    "/upload/{batch_id}",
    response_model=PaperRead,
    status_code=status.HTTP_201_CREATED
)
def upload_paper(
    batch_id: str,
    uploaded_file: UploadFile = File(...),
    session: Session = Depends(get_session)
):
    return PaperService.upload_paper(
        session,
        batch_id,
        uploaded_file
    )


@router.get(
    "",
    response_model=List[PaperRead]
)
def get_all_papers(
    session: Session = Depends(get_session)
):
    return PaperService.get_all_papers(
        session
    )


@router.get(
    "/{paper_id}",
    response_model=PaperRead
)
def get_paper(
    paper_id: str,
    session: Session = Depends(get_session)
):
    return PaperService.get_paper_by_id(
        session,
        paper_id
    )


@router.delete(
    "/{paper_id}"
)
def delete_paper(
    paper_id: str,
    session: Session = Depends(get_session)
):
    return PaperService.delete_paper(
        session,
        paper_id
    )


@router.post(
    "/{paper_id}/analyze"
)
def analyze_paper(
    paper_id: str,
    session: Session = Depends(get_session)
):
    return AnalysisService.analyze_paper(
        paper_id,
        session
    )
@router.get(
    "/{project_id}/batches",
    response_model=list[BatchRead]
)
def get_project_batches(
    project_id: str,
    session: Session = Depends(
        get_session
    )
):

    return BatchService.get_project_batches(
        project_id,
        session
    )
@router.get(
    "/{paper_id}/download"
)
def download_paper(
    paper_id: str,
    session: Session = Depends(
        get_session
    )
):

    file_path = (
        PaperService.get_paper_file(
            paper_id,
            session
        )
    )

    return FileResponse(
        path=file_path,
        filename=file_path.split("/")[-1]
    )