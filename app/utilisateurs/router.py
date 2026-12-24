from fastapi import APIRouter, Depends, Query, status

from app.auth.dependencies import get_gestionnaire
from app.core.pagination import Page, PageParams
from app.utilisateurs.dependencies import get_utilisateur_service
from app.utilisateurs.models import RoleUtilisateur
from app.utilisateurs.schemas import UtilisateurCreate, UtilisateurResponse
from app.utilisateurs.service import UtilisateurService

router = APIRouter(prefix="/utilisateurs", tags=["Comptes"])


@router.post(
    "", response_model=UtilisateurResponse, status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(get_gestionnaire)],
)
def creer_compte(
    data: UtilisateurCreate,
    service: UtilisateurService = Depends(get_utilisateur_service),
):
    return service.creer(data)


@router.get(
    "", response_model=Page[UtilisateurResponse],
    dependencies=[Depends(get_gestionnaire)],
)
def lister_comptes(
    role: RoleUtilisateur | None = Query(None),
    params: PageParams = Depends(),
    service: UtilisateurService = Depends(get_utilisateur_service),
):
    return service.lister(role, params)


@router.get(
    "/{utilisateur_id}", response_model=UtilisateurResponse,
    dependencies=[Depends(get_gestionnaire)],
)
def consulter_compte(
    utilisateur_id: int,
    service: UtilisateurService = Depends(get_utilisateur_service),
):
    return service.consulter(utilisateur_id)


@router.delete("/{utilisateur_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_compte(
    utilisateur_id: int,
    connecte: UtilisateurResponse = Depends(get_gestionnaire),
    service: UtilisateurService = Depends(get_utilisateur_service),
):
    service.supprimer(utilisateur_id, connecte.id)
