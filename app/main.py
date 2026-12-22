from fastapi import FastAPI

from app.core.exception_handlers import register_exception_handlers
from app.core.logging_config import setup_logging
from app.zones.router import router as zones_router

setup_logging()

app = FastAPI(title="SmartLogi SDMS", version="1.0.0")
register_exception_handlers(app)

app.include_router(zones_router)


@app.get("/health", tags=["Santé"])
def health():
    return {"status": "ok"}