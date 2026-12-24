from uuid import uuid4

from app.colis.models import Colis, Statut
from app.colis.schemas import (
    ColisCreate,
    ColisDetailResponse,
    ColisResponse,
    EtapeSuivi,
    SuiviResponse,
)


def to_entity(client_id: int, data: ColisCreate) -> Colis:
    return Colis(
        numero_suivi=f"TMP-{uuid4().hex}",  # remplacé juste après le flush
        description=data.description,
        poids=data.poids,
        statut=Statut.CREE,
        priorite=data.priorite,
        ville_destination=data.ville_destination,
        id_client_expediteur=client_id,
        id_destinataire=data.id_destinataire,
        id_zone=data.id_zone,
        id_livreur=None,
    )


def to_detail(colis: Colis) -> ColisDetailResponse:
    return ColisDetailResponse.model_validate(colis)


def to_response(colis: Colis) -> ColisResponse:
    return ColisResponse.model_validate(colis)


def to_suivi(colis: Colis) -> SuiviResponse:
    return SuiviResponse(
        numero_suivi=colis.numero_suivi,
        statut=colis.statut,
        priorite=colis.priorite,
        ville_destination=colis.ville_destination,
        date_creation=colis.date_creation,
        etapes=[EtapeSuivi.model_validate(ligne) for ligne in colis.historique],
    )
