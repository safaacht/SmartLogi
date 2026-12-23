from fastapi import FastAPI

from app.core.exception_handlers import register_exception_handlers
from app.core.logging_config import setup_logging
from app.zones.router import router as zones_router
from app.clients.router import router as clients_router
from app.destinataires.router import router as destinataires_router
from app.livreurs.router import router as livreurs_router
from app.colis.router import router as colis_router


setup_logging()

app = FastAPI(title="SmartLogi SDMS", version="1.0.0")
register_exception_handlers(app)


app.include_router(zones_router)
app.include_router(clients_router)
app.include_router(destinataires_router)
app.include_router(livreurs_router)
app.include_router(colis_router)



@app.get("/health", tags=["Santé"])
def health():
    return {"status": "ok"}