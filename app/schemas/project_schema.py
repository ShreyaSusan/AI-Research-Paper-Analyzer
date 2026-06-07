from typing import Optional

from pydantic import field_validator
from sqlmodel import SQLModel


class ProjectCreate(SQLModel):
    title: str
    description: Optional[str] = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str):

        value = value.strip()

        if len(value) < 3:
            raise ValueError(
                "Title must contain at least 3 characters"
            )

        if len(value) > 200:
            raise ValueError(
                "Title cannot exceed 200 characters"
            )

        return value


class ProjectUpdate(SQLModel):
    title: str
    description: Optional[str] = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str):

        value = value.strip()

        if len(value) < 3:
            raise ValueError(
                "Title must contain at least 3 characters"
            )

        if len(value) > 200:
            raise ValueError(
                "Title cannot exceed 200 characters"
            )

        return value


class ProjectRead(SQLModel):
    project_id: str
    title: str
    description: Optional[str] = None