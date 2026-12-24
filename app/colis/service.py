from abc import ABC, abstractmethod

from app.colis.models import Statut
from app.colis.schemas import ColisCreate, ColisDetailResponse, ColisResponse, ColisUpdate, FiltresColis , HistoriqueResponse, SuiviResponse
from app.core.pagination import Page, PageParams

class ColisService(ABC):
    @abstractmethod
    def creer(self, client_id: int, data: ColisCreate) -> ColisDetailResponse: ...

    @abstractmethod
    def consulter(self, colis_id: int) -> ColisDetailResponse: ...

    @abstractmethod
    def suivre(self, numero_suivi: str) -> SuiviResponse: ...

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


    @abstractmethod
    def modifier(self, colis_id: int, data: ColisUpdate) -> ColisDetailResponse: ...

    @abstractmethod
    def lister(
        self, filtres: FiltresColis, tri: str, ordre: str, params: PageParams
    ) -> Page[ColisResponse]: ...

    @abstractmethod
    def lister_du_client(
        self, client_id: int, filtres: FiltresColis, tri: str, ordre: str, params: PageParams
    ) -> Page[ColisResponse]: ...

    @abstractmethod
    def lister_du_livreur(
        self, livreur_id: int, filtres: FiltresColis, tri: str, ordre: str, params: PageParams
    ) -> Page[ColisResponse]: ...

    @abstractmethod
    def historique(self, colis_id: int) -> list[HistoriqueResponse]: ...