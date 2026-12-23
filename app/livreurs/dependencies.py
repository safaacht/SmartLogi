from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.livreurs.repository import LivreurRepository
from app.livreurs.service import LivreurService
from app.livreurs.service_impl import LivreurServiceImpl
from app.zones.dependencies import get_zone_service
from app.zones.service import ZoneService


def get_livreur_repository(db: Session = Depends(get_db)) -> LivreurRepository:
    return LivreurRepository(db)


def get_livreur_service(
    repo: LivreurRepository = Depends(get_livreur_repository),
    zone_service: ZoneService = Depends(get_zone_service),
) -> LivreurService:
    return LivreurServiceImpl(repo, zone_service)