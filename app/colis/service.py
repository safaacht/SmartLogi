from abc import ABC, abstractmethod

from app.colis.models import Statut
from app.colis.schemas import ColisCreate, ColisDetailResponse


class ColisService(ABC):
    @abstractmethod
    def creer(self, client_id: int, data: ColisCreate) -> ColisDetailResponse: ...

    @abstractmethod
    def consulter(self, colis_id: int) -> ColisDetailResponse: ...

    @abstractmethod
    def suivre(self, numero_suivi: str) -> ColisDetailResponse: ...

    @abstractmethod
    def affecter(self, colis_id: int, livreur_id: int) -> ColisDetailResponse: ...

    @abstractmethod
    def annuler_affectation(self, colis_id: int) -> ColisDetailResponse: ...

    @abstractmethod
    def changer_statut(
        self, livreur_id: int, colis_id: int, cible: Statut, commentaire: str | None
    ) -> ColisDetailResponse: ...

    @abstractmethod
    def supprimer(self, colis_id: int) -> None: ...

    @abstractmethod
    def deposer_preuve(
        self, livreur_id: int, colis_id: int, contenu: bytes
    ) -> ColisDetailResponse: ...