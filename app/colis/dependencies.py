from fastapi import Depends
from sqlalchemy.orm import Session

from app.clients.dependencies import get_client_service
from app.clients.service import ClientService
from app.colis.repository import ColisRepository
from app.colis.service import ColisService
from app.colis.service_impl import ColisServiceImpl
from app.core.database import get_db
from app.destinataires.dependencies import get_destinataire_service
from app.destinataires.service import DestinataireService
from app.livreurs.dependencies import get_livreur_service
from app.livreurs.service import LivreurService
from app.zones.dependencies import get_zone_service
from app.zones.service import ZoneService


def get_colis_repository(db: Session = Depends(get_db)) -> ColisRepository:
    return ColisRepository(db)


def get_colis_service(
    repo: ColisRepository = Depends(get_colis_repository),
    client_service: ClientService = Depends(get_client_service),
    destinataire_service: DestinataireService = Depends(get_destinataire_service),
    zone_service: ZoneService = Depends(get_zone_service),
    livreur_service: LivreurService = Depends(get_livreur_service),
    ) -> ColisService:
    return ColisServiceImpl(
        repo, client_service, destinataire_service, zone_service, livreur_service
    )