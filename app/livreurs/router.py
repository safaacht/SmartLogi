from fastapi import APIRouter, Depends, Query, status

from app.core.pagination import Page, PageParams
from app.livreurs.dependencies import get_livreur_service
from app.livreurs.schemas import LivreurCreate, LivreurResponse, LivreurUpdate
from app.livreurs.service import LivreurService

router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


@router.post("", response_model=LivreurResponse, status_code=status.HTTP_201_CREATED)
def creer_livreur(data: LivreurCreate, service: LivreurService = Depends(get_livreur_service)):
    return service.creer(data)


@router.get("", response_model=Page[LivreurResponse])
def lister_livreurs(
    q: str | None = Query(None, description="Recherche par nom, prénom ou téléphone"),
    zone_id: int | None = Query(None, description="Filtrer par zone"),
    params: PageParams = Depends(),
    service: LivreurService = Depends(get_livreur_service),
):
    return service.lister(q, zone_id, params)


@router.get("/{livreur_id}", response_model=LivreurResponse)
def consulter_livreur(livreur_id: int, service: LivreurService = Depends(get_livreur_service)):
    return service.consulter(livreur_id)


@router.put("/{livreur_id}", response_model=LivreurResponse)
def modifier_livreur(
    livreur_id: int, data: LivreurUpdate, service: LivreurService = Depends(get_livreur_service)
):
    return service.modifier(livreur_id, data)


@router.delete("/{livreur_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_livreur(livreur_id: int, service: LivreurService = Depends(get_livreur_service)):
    service.supprimer(livreur_id)