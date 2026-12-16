import logging

from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.response_utils import error_response

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(HTTPException)
    async def http_exception_handler(
        request: Request,
        exc: HTTPException
    ):
        return JSONResponse(
            status_code=exc.status_code,
            content=error_response(
                message=str(exc.detail)
            )
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError
    ):
        return JSONResponse(
            status_code=422,
            content=error_response(
                message="Request validation failed",
                details=exc.errors()
            )
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(
        request: Request,
        exc: Exception
    ):
        logger.exception(
            "Unhandled error: %s %s",
            request.method,
            request.url.path
        )

        return JSONResponse(
            status_code=500,
            content=error_response(
                message="Internal server error",
                details="An unexpected error occurred."
            )
        )