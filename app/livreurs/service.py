from abc import ABC, abstractmethod

from app.core.pagination import Page, PageParams
from app.livreurs.schemas import LivreurCreate, LivreurResponse, LivreurUpdate


class LivreurService(ABC):
    @abstractmethod
    def creer(self, data: LivreurCreate) -> LivreurResponse: ...

    @abstractmethod
    def consulter(self, livreur_id: int) -> LivreurResponse: ...

    @abstractmethod
    def lister(
        self, q: str | None, zone_id: int | None, params: PageParams
    ) -> Page[LivreurResponse]: ...

    @abstractmethod
    def modifier(self, livreur_id: int, data: LivreurUpdate) -> LivreurResponse: ...

    @abstractmethod
    def supprimer(self, livreur_id: int) -> None: ...


    @abstractmethod
    def compter_colis_non_livres(self, livreur_id: int) -> int: ...