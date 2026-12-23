from fastapi import APIRouter, Depends, File, UploadFile, status

from app.colis.dependencies import get_colis_service
from app.colis.schemas import ColisCreate, ColisDetailResponse
from app.colis.service import ColisService
from app.colis.schemas import (
    AffectationRequest,
    ChangementStatutRequest,
    ColisCreate,
    ColisDetailResponse,
)
from app.core.storage import MAX_PREUVE_OCTETS



router = APIRouter(tags=["Colis"])


@router.post(
    "/clients/{client_id}/colis",
    response_model=ColisDetailResponse,
    status_code=status.HTTP_201_CREATED,
)
def creer_colis(
    client_id: int, data: ColisCreate, service: ColisService = Depends(get_colis_service)
):
    return service.creer(client_id, data)


@router.get("/colis/suivi/{numero_suivi}", response_model=ColisDetailResponse)
def suivre_colis(numero_suivi: str, service: ColisService = Depends(get_colis_service)):
    return service.suivre(numero_suivi)


@router.get("/colis/{colis_id}", response_model=ColisDetailResponse)
def consulter_colis(colis_id: int, service: ColisService = Depends(get_colis_service)):
    return service.consulter(colis_id)

@router.put("/colis/{colis_id}/livreur", response_model=ColisDetailResponse)
def affecter_colis(
    colis_id: int,
    data: AffectationRequest,
    service: ColisService = Depends(get_colis_service),
):
    return service.affecter(colis_id, data.id_livreur)


@router.delete("/colis/{colis_id}/livreur", response_model=ColisDetailResponse)
def annuler_affectation(colis_id: int, service: ColisService = Depends(get_colis_service)):
    return service.annuler_affectation(colis_id)


@router.patch(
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

@router.delete("/colis/{colis_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_colis(colis_id: int, service: ColisService = Depends(get_colis_service)):
    service.supprimer(colis_id)


@router.post(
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