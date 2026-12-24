from fastapi import Depends
from sqlalchemy.orm import Session

from app.clients.dependencies import get_client_service
from app.clients.service import ClientService
from app.core.database import get_db
from app.livreurs.dependencies import get_livreur_service
from app.livreurs.service import LivreurService
from app.utilisateurs.repository import UtilisateurRepository
from app.utilisateurs.service import UtilisateurService
from app.utilisateurs.service_impl import UtilisateurServiceImpl


def get_utilisateur_repository(db: Session = Depends(get_db)) -> UtilisateurRepository:
    return UtilisateurRepository(db)


def get_utilisateur_service(
    repo: UtilisateurRepository = Depends(get_utilisateur_repository),
    client_service: ClientService = Depends(get_client_service),
    livreur_service: LivreurService = Depends(get_livreur_service),
) -> UtilisateurService:
    return UtilisateurServiceImpl(repo, client_service, livreur_service)
