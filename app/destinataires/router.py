from fastapi import APIRouter, Depends, Query, status

from app.auth.dependencies import get_gestionnaire, get_gestionnaire_ou_client
from app.core.pagination import Page, PageParams
from app.destinataires.dependencies import get_destinataire_service
from app.destinataires.schemas import (
    DestinataireCreate,
    DestinataireResponse,
    DestinataireUpdate,
)
from app.destinataires.service import DestinataireService

router = APIRouter(prefix="/destinataires", tags=["Destinataires"])


@router.post(
    "", response_model=DestinataireResponse, status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(get_gestionnaire_ou_client)],
)
def creer_destinataire(
    data: DestinataireCreate, service: DestinataireService = Depends(get_destinataire_service)
):
    return service.creer(data)


@router.get(
    "", response_model=Page[DestinataireResponse],
    dependencies=[Depends(get_gestionnaire)],
)
def lister_destinataires(
    q: str | None = Query(None, description="Recherche par nom, prénom ou email"),
    params: PageParams = Depends(),
    service: DestinataireService = Depends(get_destinataire_service),
):
    return service.lister(q, params)


@router.get(
    "/{destinataire_id}", response_model=DestinataireResponse,
    dependencies=[Depends(get_gestionnaire)],
)
def consulter_destinataire(
    destinataire_id: int, service: DestinataireService = Depends(get_destinataire_service)
):
    return service.consulter(destinataire_id)


@router.put(
    "/{destinataire_id}", response_model=DestinataireResponse,
    dependencies=[Depends(get_gestionnaire)],
)
def modifier_destinataire(
    destinataire_id: int,
    data: DestinataireUpdate,
    service: DestinataireService = Depends(get_destinataire_service),
):
    return service.modifier(destinataire_id, data)


@router.delete(
    "/{destinataire_id}", status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(get_gestionnaire)],
)
def supprimer_destinataire(
    destinataire_id: int, service: DestinataireService = Depends(get_destinataire_service)
):
    service.supprimer(destinataire_id)