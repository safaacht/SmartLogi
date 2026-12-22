from app.destinataires.models import Destinataire
from app.destinataires.schemas import DestinataireCreate, DestinataireResponse


def to_entity(data: DestinataireCreate) -> Destinataire:
    return Destinataire(**data.model_dump())


def to_response(destinataire: Destinataire) -> DestinataireResponse:
    return DestinataireResponse.model_validate(destinataire)