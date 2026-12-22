from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.destinataires.repository import DestinataireRepository
from app.destinataires.service import DestinataireService
from app.destinataires.service_impl import DestinataireServiceImpl


def get_destinataire_repository(db: Session = Depends(get_db)) -> DestinataireRepository:
    return DestinataireRepository(db)


def get_destinataire_service(
    repo: DestinataireRepository = Depends(get_destinataire_repository),
) -> DestinataireService:
    return DestinataireServiceImpl(repo)