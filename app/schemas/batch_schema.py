from pydantic import field_validator
from sqlmodel import SQLModel


class BatchCreate(SQLModel):
    project_id: str
    batch_name: str

    @field_validator("batch_name")
    @classmethod
    def validate_batch_name(cls, value: str):
        value = value.strip()

        if len(value) < 3:
            raise ValueError(
                "Batch name must contain at least 3 characters"
            )

        if len(value) > 200:
            raise ValueError(
                "Batch name cannot exceed 200 characters"
            )

        return value


class BatchUpdate(SQLModel):
    batch_name: str

    @field_validator("batch_name")
    @classmethod
    def validate_batch_name(cls, value: str):
        value = value.strip()

        if len(value) < 3:
            raise ValueError(
                "Batch name must contain at least 3 characters"
            )

        if len(value) > 200:
            raise ValueError(
                "Batch name cannot exceed 200 characters"
            )

        return value


class BatchRead(SQLModel):
    batch_id: str
    project_id: str
    batch_name: str