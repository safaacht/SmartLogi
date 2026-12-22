from fastapi import APIRouter, Depends, Query, status

from app.clients.dependencies import get_client_service
from app.clients.schemas import ClientCreate, ClientResponse, ClientUpdate
from app.clients.service import ClientService
from app.core.pagination import Page, PageParams

router = APIRouter(prefix="/clients", tags=["Clients expéditeurs"])


@router.post("", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
def creer_client(data: ClientCreate, service: ClientService = Depends(get_client_service)):
    return service.creer(data)


@router.get("", response_model=Page[ClientResponse])
def lister_clients(
    q: str | None = Query(None, description="Recherche par nom, prénom ou email"),
    params: PageParams = Depends(),
    service: ClientService = Depends(get_client_service),
):
    return service.lister(q, params)


@router.get("/{client_id}", response_model=ClientResponse)
def consulter_client(client_id: int, service: ClientService = Depends(get_client_service)):
    return service.consulter(client_id)


@router.put("/{client_id}", response_model=ClientResponse)
def modifier_client(
    client_id: int, data: ClientUpdate, service: ClientService = Depends(get_client_service)
):
    return service.modifier(client_id, data)


@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_client(client_id: int, service: ClientService = Depends(get_client_service)):
    service.supprimer(client_id)