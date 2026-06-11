import os
from uuid import uuid4

import fitz

from fastapi import UploadFile
from sqlmodel import Session
from sqlmodel import select

from app.models import paper
from app.models.batch import Batch
from app.models.paper import Paper
from app.models.paper_chunk import PaperChunk

from app.core.exceptions import (
    BatchNotFoundError,
    PaperNotFoundError,
    InvalidFileTypeError,
    EmptyPDFError,
    PaperNotFoundError
)
import logging
logger = logging.getLogger(__name__)

UPLOAD_FOLDER = "uploads"


class PaperService:

    @staticmethod
    def upload_paper(
        session: Session,
        batch_id: str,
        uploaded_file: UploadFile
    ):

        batch = session.get(
            Batch,
            batch_id
        )

        if not batch:
            raise BatchNotFoundError(
                f"Batch {batch_id} not found"
            )

        if not uploaded_file.filename.lower().endswith(
            ".pdf"
        ):
            raise InvalidFileTypeError(
                "Only PDF files are allowed"
            )

        os.makedirs(
            UPLOAD_FOLDER,
            exist_ok=True
        )

        unique_filename = (
            f"{uuid4()}.pdf"
        )

        file_path = os.path.join(
            UPLOAD_FOLDER,
            unique_filename
        )

        with open(
            file_path,
            "wb"
        ) as file:
            file.write(
                uploaded_file.file.read()
            )

        extracted_text = (
            PaperService._extract_text(
                file_path
            )
        )

        if not extracted_text.strip():
            raise EmptyPDFError(
                "Uploaded PDF contains no text"
            )

        paper = Paper(
            batch_id=batch_id,
            title=uploaded_file.filename,
            file_path=file_path
        )

        session.add(paper)
        session.commit()
        session.refresh(paper)

        PaperService._create_chunks(
            session,
            paper.paper_id,
            extracted_text
        )
        logger.info("Paper Uploaded") 
        return paper
    

    @staticmethod
    def get_all_papers(
        session: Session
    ):
        return session.exec(
            select(Paper)
        ).all()

    @staticmethod
    def get_paper_by_id(
        session: Session,
        paper_id: str
    ):

        paper = session.get(
            Paper,
            paper_id
        )

        if not paper:
            raise PaperNotFoundError(
                f"Paper {paper_id} not found"
            )

        return paper

    @staticmethod
    def delete_paper(
        session: Session,
        paper_id: str
    ):

        paper = session.get(
            Paper,
            paper_id
        )

        if not paper:
            logger.warning(f"Paper {paper_id} not found")
            raise PaperNotFoundError(
                f"Paper {paper_id} not found"
            )

        chunks = session.exec(
            select(PaperChunk).where(
                PaperChunk.paper_id == paper_id
            )
        ).all()

        for chunk in chunks:
            session.delete(chunk)

        if os.path.exists(
            paper.file_path
        ):
            os.remove(
                paper.file_path
            )

        session.delete(paper)

        session.commit()

        return {
            "message": "Paper deleted successfully"
        }

    @staticmethod
    def _extract_text(
        file_path: str
    ):

        document = fitz.open(
            file_path
        )

        text = ""

        for page in document:
            text += page.get_text()

        document.close()

        return text

    @staticmethod
    def _create_chunks(
        session: Session,
        paper_id: str,
        text: str
    ):

        chunk_size = 1500

        chunks = []

        for index, start in enumerate(
            range(
                0,
                len(text),
                chunk_size
            )
        ):

            chunk_text = text[
                start:start + chunk_size
            ]

            chunks.append(
                PaperChunk(
                    paper_id=paper_id,
                    chunk_text=chunk_text,
                    chunk_index=index
                )
            )

        session.add_all(chunks)
        session.commit()
    @staticmethod
    def get_batch_papers(
    batch_id: str,
    session: Session
):

        papers = session.exec(
        select(Paper).where(
            Paper.batch_id == batch_id
        )).all()

        return papers
    @staticmethod
    def get_paper_file(
    paper_id: str,
    session: Session
):

        paper = session.get(
        Paper,
        paper_id
    )

        if not paper:
            logger.warning(f"Paper {paper_id} not found")
            raise PaperNotFoundError()

        return paper.file_path