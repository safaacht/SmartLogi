import logging

from fastapi import FastAPI , Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.exceptions import SDMSException

logger = logging.getLogger("sdms")


def error_response(status_code: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(
        status_code = status_code,
        content = {"error" : {"code" : code , "message" : message}},
    )

async def sdms_exception_handler(request: Request, exc: SDMSException):
    reponse = error_response(exc.status_code, exc.code, exc.message)
    if exc.status_code == 401:
        reponse.headers["WWW-Authenticate"] = "Bearer"
    return reponse


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    details = "; ".join(
        f"{'.'.join(str(p) for p in e['loc'][1:])}: {e['msg']}" for e in exc.errors()
    )
    return error_response(422, "VALIDATION_ERROR", details or "Données invalides")


async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    return error_response(exc.status_code, "HTTP_ERROR", str(exc.detail))


async def unhandled_exception_handler(request: Request, exc: Exception):
    # Le détail va dans les logs, jamais dans la réponse
    logger.exception("Erreur technique sur %s %s", request.method, request.url.path)
    return error_response(500, "INTERNAL_ERROR", "Erreur interne du serveur")


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(SDMSException, sdms_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(Exception, unhandled_exception_handler)