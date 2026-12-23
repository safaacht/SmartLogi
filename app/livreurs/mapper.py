from app.livreurs.models import Livreur
from app.livreurs.schemas import LivreurCreate, LivreurResponse


def to_entity(data: LivreurCreate) -> Livreur:
    return Livreur(**data.model_dump())


def to_response(livreur: Livreur) -> LivreurResponse:
    return LivreurResponse.model_validate(livreur)