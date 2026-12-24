from fastapi import Depends, FastAPI

from app.auth.dependencies import get_gestionnaire
from app.auth.router import router as auth_router

from app.core.exception_handlers import register_exception_handlers
from app.core.logging_config import setup_logging
from app.zones.router import router as zones_router
from app.clients.router import router as clients_router
from app.destinataires.router import router as destinataires_router
from app.livreurs.router import router as livreurs_router
from app.colis.router import router_client, router_gestion, router_livreur, router_public
from app.utilisateurs.router import router as utilisateurs_router


setup_logging()

app = FastAPI(title="SmartLogi SDMS", version="1.0.0")
register_exception_handlers(app)


gestionnaire_seul = [Depends(get_gestionnaire)]

app.include_router(auth_router)
app.include_router(utilisateurs_router)
app.include_router(zones_router)
app.include_router(clients_router, dependencies=gestionnaire_seul)
app.include_router(destinataires_router)
app.include_router(livreurs_router, dependencies=gestionnaire_seul)
app.include_router(router_client)
app.include_router(router_gestion)
app.include_router(router_livreur)
app.include_router(router_public)
