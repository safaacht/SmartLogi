from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from dataclasses import dataclass

from app.colis.models import Priorite, Statut


class ColisCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    description: str = Field(min_length=1, max_length=500, examples=["Ordinateur portable"])
    poids: Decimal = Field(gt=0, max_digits=8, decimal_places=2, examples=["2.50"])
    priorite: Priorite = Priorite.NORMALE
    ville_destination: str = Field(min_length=1, max_length=100, examples=["Casablanca"])
    id_destinataire: int = Field(gt=0)
    id_zone: int = Field(gt=0)


class HistoriqueResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    statut: Statut
    date_changement: datetime
    commentaire: str | None


class EtapeSuivi(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    statut: Statut
    date_changement: datetime


class SuiviResponse(BaseModel):
    """Suivi public : ni commentaire ni donnée personnelle."""

    numero_suivi: str
    statut: Statut
    priorite: Priorite
    ville_destination: str
    date_creation: datetime
    etapes: list[EtapeSuivi]


class ColisResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    numero_suivi: str
    description: str
    poids: Decimal
    statut: Statut
    priorite: Priorite
    ville_destination: str
    date_creation: datetime
    chemin_preuve_livraison: str | None
    id_client_expediteur: int
    id_destinataire: int
    id_zone: int
    id_livreur: int | None


class ColisDetailResponse(ColisResponse):
    historique: list[HistoriqueResponse]


class AffectationRequest(BaseModel):
    id_livreur: int = Field(gt=0, examples=[1])


class ChangementStatutRequest(BaseModel):
    statut: Statut = Field(description="Statut cible (le suivant dans l'ordre)")
    commentaire: str | None = Field(default=None, max_length=500)    


class ColisUpdate(BaseModel):
    # extra="forbid" : envoyer "statut" ou "numero_suivi" donne une erreur 422
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    description: str | None = Field(default=None, min_length=1, max_length=500)
    poids: Decimal | None = Field(default=None, gt=0, max_digits=8, decimal_places=2)
    priorite: Priorite | None = None
    ville_destination: str | None = Field(default=None, min_length=1, max_length=100)
    id_destinataire: int | None = Field(default=None, gt=0)
    id_zone: int | None = Field(default=None, gt=0)


@dataclass
class FiltresColis:
    statut: Statut | None = None
    zone_id: int | None = None
    ville: str | None = None
    priorite: Priorite | None = None
    livreur_id: int | None = None
    client_id: int | None = None
    en_cours: bool | None = None  # True : pas LIVRE, False : LIVRE
    q: str | None = None    