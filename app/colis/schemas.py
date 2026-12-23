from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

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