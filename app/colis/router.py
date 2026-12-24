from typing import Literal

from fastapi import APIRouter, Depends, File, Query, UploadFile, status

from app.auth.dependencies import (
    get_client_proprietaire,
    get_gestionnaire,
    get_livreur_proprietaire,
)
from app.colis.dependencies import get_colis_service
from app.colis.models import Priorite, Statut
from app.colis.schemas import (
    AffectationRequest,
    ChangementStatutRequest,
    ColisCreate,
    ColisDetailResponse,
    ColisResponse,
    ColisUpdate,
    FiltresColis,
    HistoriqueResponse,
    SuiviResponse,
)
from app.colis.service import ColisService
from app.core.pagination import Page, PageParams
from app.core.storage import MAX_PREUVE_OCTETS



#router par acteur : la protection se pose sur le router entier
router_client = APIRouter(tags=["Colis - client"], dependencies=[Depends(get_client_proprietaire)])
router_gestion = APIRouter(tags=["Colis - gestion"], dependencies=[Depends(get_gestionnaire)])
router_livreur = APIRouter(tags=["Colis - livreur"], dependencies=[Depends(get_livreur_proprietaire)])
router_public = APIRouter(tags=["Suivi public"])


@router_client.post(
    "/clients/{client_id}/colis",
    response_model=ColisDetailResponse,
    status_code=status.HTTP_201_CREATED,
)
def creer_colis(
    client_id: int, data: ColisCreate, service: ColisService = Depends(get_colis_service)
):
    return service.creer(client_id, data)


@router_public.get("/suivi/{numero_suivi}", response_model=SuiviResponse)
def suivre_colis(numero_suivi: str, service: ColisService = Depends(get_colis_service)):
    return service.suivre(numero_suivi)


@router_gestion.get("/colis/{colis_id}", response_model=ColisDetailResponse)
def consulter_colis(colis_id: int, service: ColisService = Depends(get_colis_service)):
    return service.consulter(colis_id)

@router_gestion.put("/colis/{colis_id}/livreur", response_model=ColisDetailResponse)
def affecter_colis(
    colis_id: int,
    data: AffectationRequest,
    service: ColisService = Depends(get_colis_service),
):
    return service.affecter(colis_id, data.id_livreur)


@router_gestion.delete("/colis/{colis_id}/livreur", response_model=ColisDetailResponse)
def annuler_affectation(colis_id: int, service: ColisService = Depends(get_colis_service)):
    return service.annuler_affectation(colis_id)


@router_livreur.patch(
    "/livreurs/{livreur_id}/colis/{colis_id}/statut",
    response_model=ColisDetailResponse,
)
def changer_statut(
    livreur_id: int,
    colis_id: int,
    data: ChangementStatutRequest,
    service: ColisService = Depends(get_colis_service),
):
    return service.changer_statut(livreur_id, colis_id, data.statut, data.commentaire)

@router_gestion.delete("/colis/{colis_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_colis(colis_id: int, service: ColisService = Depends(get_colis_service)):
    service.supprimer(colis_id)


@router_livreur.put(
    "/livreurs/{livreur_id}/colis/{colis_id}/preuve",
    response_model=ColisDetailResponse,
)
def deposer_preuve(
    livreur_id: int,
    colis_id: int,
    fichier: UploadFile = File(...),
    service: ColisService = Depends(get_colis_service),
):
    # On lit au plus 5 Mo + 1 octet : assez pour détecter un fichier trop gros
    contenu = fichier.file.read(MAX_PREUVE_OCTETS + 1)
    return service.deposer_preuve(livreur_id, colis_id, contenu)


TriColis = Literal["date_creation", "priorite", "statut", "ville", "poids"]


class TriParams:
    def __init__(
        self,
        tri: TriColis = Query("date_creation", description="Champ de tri"),
        ordre: Literal["asc", "desc"] = Query("desc"),
    ):
        self.tri = tri
        self.ordre = ordre


def filtres_gestionnaire(
    statut: Statut | None = Query(None),
    zone_id: int | None = Query(None),
    ville: str | None = Query(None),
    priorite: Priorite | None = Query(None),
    livreur_id: int | None = Query(None),
    q: str | None = Query(None, description="Numéro de suivi, description ou ville"),
) -> FiltresColis:
    return FiltresColis(
        statut=statut, zone_id=zone_id, ville=ville,
        priorite=priorite, livreur_id=livreur_id, q=q,
    )


def filtres_client(
    etat: Literal["en_cours", "livres"] | None = Query(None),
    statut: Statut | None = Query(None),
    ville: str | None = Query(None),
    priorite: Priorite | None = Query(None),
    q: str | None = Query(None),
) -> FiltresColis:
    en_cours = None if etat is None else (etat == "en_cours")
    return FiltresColis(
        statut=statut, ville=ville, priorite=priorite, q=q, en_cours=en_cours
    )


def filtres_livreur(
    statut: Statut | None = Query(None),
    zone_id: int | None = Query(None),
    ville: str | None = Query(None),
    priorite: Priorite | None = Query(None),
    q: str | None = Query(None),
) -> FiltresColis:
    return FiltresColis(
        statut=statut, zone_id=zone_id, ville=ville, priorite=priorite, q=q
    )


@router_gestion.patch("/colis/{colis_id}", response_model=ColisDetailResponse)
def modifier_colis(
    colis_id: int, data: ColisUpdate, service: ColisService = Depends(get_colis_service)
):
    return service.modifier(colis_id, data)


@router_gestion.get("/colis", response_model=Page[ColisResponse])
def lister_colis(
    filtres: FiltresColis = Depends(filtres_gestionnaire),
    tri: TriParams = Depends(),
    params: PageParams = Depends(),
    service: ColisService = Depends(get_colis_service),
):
    return service.lister(filtres, tri.tri, tri.ordre, params)


@router_client.get("/clients/{client_id}/colis", response_model=Page[ColisResponse])
def lister_colis_du_client(
    client_id: int,
    filtres: FiltresColis = Depends(filtres_client),
    tri: TriParams = Depends(),
    params: PageParams = Depends(),
    service: ColisService = Depends(get_colis_service),
):
    return service.lister_du_client(client_id, filtres, tri.tri, tri.ordre, params)


@router_livreur.get("/livreurs/{livreur_id}/colis", response_model=Page[ColisResponse])
def lister_colis_du_livreur(
    livreur_id: int,
    filtres: FiltresColis = Depends(filtres_livreur),
    tri: TriParams = Depends(),
    params: PageParams = Depends(),
    service: ColisService = Depends(get_colis_service),
):
    return service.lister_du_livreur(livreur_id, filtres, tri.tri, tri.ordre, params)


@router_gestion.get("/colis/{colis_id}/historique", response_model=list[HistoriqueResponse])
def historique_colis(colis_id: int, service: ColisService = Depends(get_colis_service)):
    return service.historique(colis_id)