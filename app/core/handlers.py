from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import (
    ProjectNotFoundError,
    BatchNotFoundError,
    PaperNotFoundError,
    AnalysisNotFoundError,
    ComparisonNotFoundError,
    GapNotFoundError,
    DuplicateProjectError,
    DuplicatePaperError,
    InvalidFileTypeError,
    InsufficientPapersError,
    InvalidWorkflowError,
    DuplicateBatchError,
    EmptyPDFError,

)


def register_exception_handlers(app: FastAPI):

    async def not_found_handler(
        request: Request,
        exc: Exception
    ):
        return JSONResponse(
            status_code=404,
            content={
                "detail": str(exc)
            }
        )

    async def bad_request_handler(
        request: Request,
        exc: Exception
    ):
        return JSONResponse(
            status_code=400,
            content={
                "detail": str(exc)
            }
        )

    app.add_exception_handler(
        ProjectNotFoundError,
        not_found_handler
    )

    app.add_exception_handler(
        BatchNotFoundError,
        not_found_handler
    )

    app.add_exception_handler(
        PaperNotFoundError,
        not_found_handler
    )

    app.add_exception_handler(
        AnalysisNotFoundError,
        not_found_handler
    )

    app.add_exception_handler(
        ComparisonNotFoundError,
        not_found_handler
    )

    app.add_exception_handler(
        GapNotFoundError,
        not_found_handler
    )

    app.add_exception_handler(
        DuplicateProjectError,
        bad_request_handler
    )

    app.add_exception_handler(
        DuplicatePaperError,
        bad_request_handler
    )

    app.add_exception_handler(
        InvalidFileTypeError,
        bad_request_handler
    )

    app.add_exception_handler(
        InsufficientPapersError,
        bad_request_handler
    )

    app.add_exception_handler(
        InvalidWorkflowError,
        bad_request_handler
    )

    @app.exception_handler(Exception)
    async def internal_server_error(
        request: Request,
        exc: Exception
    ):
        return JSONResponse(
            status_code=500,
            content={
                "detail": "Internal Server Error"
            }
        )
    app.add_exception_handler(
    DuplicateBatchError,
    bad_request_handler
)
    app.add_exception_handler(
    EmptyPDFError,
    bad_request_handler
)
    @app.exception_handler(
    AnalysisNotFoundError
)
    async def analysis_not_found_handler(
    request,
    exc
):
        return JSONResponse(
        status_code=404,
        content={
            "detail": "Analysis not found"
        }
    )