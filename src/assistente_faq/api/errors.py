import subprocess

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(ValueError)
    def handle_value_error(request: Request, exc: ValueError) -> JSONResponse:
        return JSONResponse(status_code=422, content={"detail": str(exc)})

    @app.exception_handler(subprocess.CalledProcessError)
    def handle_clone_failed(request: Request, exc: subprocess.CalledProcessError) -> JSONResponse:
        return JSONResponse(
            status_code=422,
            content={"detail": "Não foi possível clonar o repositório."},
        )

    @app.exception_handler(subprocess.TimeoutExpired)
    def handle_clone_timeout(request: Request, exc: subprocess.TimeoutExpired) -> JSONResponse:
        return JSONResponse(
            status_code=504,
            content={"detail": "Tempo esgotado ao clonar o repositório."},
        )
