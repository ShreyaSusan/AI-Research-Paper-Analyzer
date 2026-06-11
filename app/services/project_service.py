from sqlmodel import Session
from sqlmodel import select
from sqlalchemy import func

from app.models.project import Project

from app.schemas.project_schema import (
    ProjectCreate,
    ProjectUpdate
)

from app.core.exceptions import (
    ProjectNotFoundError,
    DuplicateProjectError
)

import logging

logger = logging.getLogger(__name__)

class ProjectService:

    @staticmethod
    def create_project(
        session: Session,
        project_data: ProjectCreate
    ):

        existing_project = session.exec(
            select(Project).where(
                func.lower(Project.title)
                == project_data.title.lower()
            )
        ).first()

        if existing_project:
            raise DuplicateProjectError(
                "Project with this title already exists"
            )

        project = Project(
            title=project_data.title.strip(),
            description=project_data.description
        )

        session.add(project)
        session.commit()
        session.refresh(project)
        logger.info("Project created")
        return project
    
    @staticmethod
    def get_all_projects(
        session: Session
    ):

        return session.exec(
            select(Project)
        ).all()

    @staticmethod
    def get_project_by_id(
        session: Session,
        project_id: str
    ):

        project = session.get(
            Project,
            project_id
        )

        if not project:
            raise ProjectNotFoundError(
                f"Project {project_id} not found"
            )

        return project

    @staticmethod
    def update_project(
        session: Session,
        project_id: str,
        project_data: ProjectUpdate
    ):

        project = session.get(
            Project,
            project_id
        )

        if not project:
            logger.warning(f"Project {project_id} not found")
            raise ProjectNotFoundError(
                f"Project {project_id} not found"
            )

        existing_project = session.exec(
            select(Project).where(
                func.lower(Project.title)
                == project_data.title.lower()
            )
        ).first()

        if (
            existing_project
            and existing_project.project_id
            != project_id
        ):
            raise DuplicateProjectError(
                "Project with this title already exists"
            )

        project.title = project_data.title.strip()
        project.description = (
            project_data.description
        )

        session.add(project)
        session.commit()
        session.refresh(project)

        return project

    @staticmethod
    def delete_project(
        session: Session,
        project_id: str
    ):

        project = session.get(
            Project,
            project_id
        )

        if not project:
            logger.warning(f"Project {project_id} not found")
            raise ProjectNotFoundError(
                f"Project {project_id} not found"
            )

        session.delete(project)
        session.commit()

        return {
            "message": "Project deleted successfully"
        }