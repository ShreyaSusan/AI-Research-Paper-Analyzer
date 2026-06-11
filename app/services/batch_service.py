from sqlmodel import Session
from sqlalchemy import func
from sqlmodel import Session, select

from app.models.batch import Batch
from app.models.project import Project

from app.schemas.batch_schema import (
    BatchCreate,
    BatchUpdate
)

from app.core.exceptions import (
    BatchNotFoundError,
    ProjectNotFoundError,
    DuplicateBatchError
)
import logging
logger = logging.getLogger(__name__)

class BatchService:

    @staticmethod
    def create_batch(
        session: Session,
        batch_data: BatchCreate
    ):

        project = session.get(
            Project,
            batch_data.project_id
        )

        if not project:
            raise ProjectNotFoundError(
                f"Project {batch_data.project_id} not found"
            )

        existing_batch = session.exec(
            select(Batch).where(
                Batch.project_id == batch_data.project_id,
                func.lower(Batch.batch_name)
                == batch_data.batch_name.lower()
            )
        ).first()

        if existing_batch:
            raise DuplicateBatchError(
                "Batch with this name already exists in the project"
            )

        batch = Batch(
            project_id=batch_data.project_id,
            batch_name=batch_data.batch_name.strip()
        )

        session.add(batch)
        session.commit()
        session.refresh(batch)
        logger.info("Batch created")
        return batch
    
    @staticmethod
    def get_all_batches(
        session: Session
    ):
        return session.exec(
            select(Batch)
        ).all()

    @staticmethod
    def get_batch_by_id(
        session: Session,
        batch_id: str
    ):

        batch = session.get(
            Batch,
            batch_id
        )

        if not batch:
            logger.warning(f"Batch {batch_id} not found")
            raise BatchNotFoundError(
                f"Batch {batch_id} not found"
            )

        return batch

    @staticmethod
    def update_batch(
        session: Session,
        batch_id: str,
        batch_data: BatchUpdate
    ):

        batch = session.get(
            Batch,
            batch_id
        )

        if not batch:
            logger.warning(f"Batch {batch_id} not found")
            raise BatchNotFoundError(
                f"Batch {batch_id} not found"
            )

        duplicate = session.exec(
            select(Batch).where(
                Batch.project_id == batch.project_id,
                func.lower(Batch.batch_name)
                == batch_data.batch_name.lower()
            )
        ).first()

        if (
            duplicate
            and duplicate.batch_id != batch_id
        ):
            raise DuplicateBatchError(
                "Batch with this name already exists in the project"
            )

        batch.batch_name = (
            batch_data.batch_name.strip()
        )

        session.add(batch)
        session.commit()
        session.refresh(batch)

        return batch

    @staticmethod
    def delete_batch(
        session: Session,
        batch_id: str
    ):

        batch = session.get(
            Batch,
            batch_id
        )

        if not batch:
            raise BatchNotFoundError(
                f"Batch {batch_id} not found"
            )

        session.delete(batch)
        session.commit()

        return {
            "message": "Batch deleted successfully"
        }
    @staticmethod
    def get_project_batches(
    project_id: str,
    session: Session
):

        batches = session.exec(
        select(Batch).where(
            Batch.project_id == project_id
        )
    ).all()

        return batches