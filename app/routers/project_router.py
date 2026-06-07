from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import status

from sqlmodel import Session

from app.core.database import get_session

from app.schemas.project_schema import (
    ProjectCreate,
    ProjectUpdate,
    ProjectRead
)

from app.services.gap_service import GapService
from app.services.project_service import (
    ProjectService
)
from app.services.project_stats_service import (
    ProjectStatsService
)

from app.schemas.project_stats_schema import (
    ProjectStatsRead
)

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


@router.post(
    "",
    response_model=ProjectRead,
    status_code=status.HTTP_201_CREATED
)
def create_project(
    project_data: ProjectCreate,
    session: Session = Depends(get_session)
):
    return ProjectService.create_project(
        session,
        project_data
    )


@router.get(
    "",
    response_model=List[ProjectRead]
)
def get_all_projects(
    session: Session = Depends(get_session)
):
    return ProjectService.get_all_projects(
        session
    )


@router.get(
    "/{project_id}",
    response_model=ProjectRead
)
def get_project(
    project_id: str,
    session: Session = Depends(get_session)
):
    return ProjectService.get_project_by_id(
        session,
        project_id
    )


@router.put(
    "/{project_id}",
    response_model=ProjectRead
)
def update_project(
    project_id: str,
    project_data: ProjectUpdate,
    session: Session = Depends(get_session)
):
    return ProjectService.update_project(
        session,
        project_id,
        project_data
    )


@router.delete(
    "/{project_id}"
)
def delete_project(
    project_id: str,
    session: Session = Depends(get_session)
):
    return ProjectService.delete_project(
        session,
        project_id
    )
@router.post(
    "/{project_id}/generate-gaps"
)
def generate_gaps(
    project_id: str,
    session: Session = Depends(
        get_session
    )
):
    return GapService.generate_gaps(
        project_id,
        session
    )
from app.services.gap_service import (
    GapService
)

from app.schemas.gap_schema import (
    GapRead
)
@router.post(
    "/{project_id}/generate-gaps",
    response_model=list[GapRead]
)
def generate_gaps(
    project_id: str,
    session: Session = Depends(get_session)
):
    return GapService.generate_gaps(
        project_id,
        session
    )
@router.get(
    "/{project_id}/gaps",
    response_model=list[GapRead]
)
def get_project_gaps(
    project_id: str,
    session: Session = Depends(
        get_session
    )
):

    return GapService.get_project_gaps(
        project_id,
        session
    )
from app.services.comparison_service import (
    ComparisonService
)

from app.schemas.comparison_schema import (
    ComparisonRead
)
@router.post(
    "/{project_id}/compare",
    response_model=ComparisonRead
)
def generate_comparison(
    project_id: str,
    session: Session = Depends(
        get_session
    )
):

    return ComparisonService.generate_comparison(
        project_id,
        session
    )
@router.get(
    "/{project_id}/comparison",
    response_model=ComparisonRead
)
def get_comparison(
    project_id: str,
    session: Session = Depends(
        get_session
    )
):

    return ComparisonService.get_comparison(
        project_id,
        session
    )
@router.get(
    "/{project_id}/stats",
    response_model=ProjectStatsRead
)
def get_project_stats(
    project_id: str,
    session: Session = Depends(
        get_session
    )
):

    return ProjectStatsService.get_stats(
        project_id,
        session
    )