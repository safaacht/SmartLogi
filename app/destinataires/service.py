from abc import ABC, abstractmethod

from app.core.pagination import Page, PageParams
from app.destinataires.schemas import (
    DestinataireCreate,
    DestinataireResponse,
    DestinataireUpdate,
)


class DestinataireService(ABC):
    @abstractmethod
    def creer(self, data: DestinataireCreate) -> DestinataireResponse: ...

    @abstractmethod
    def consulter(self, destinataire_id: int) -> DestinataireResponse: ...

    @abstractmethod
    def lister(self, q: str | None, params: PageParams) -> Page[DestinataireResponse]: ...

    @abstractmethod
    def modifier(self, destinataire_id: int, data: DestinataireUpdate) -> DestinataireResponse: ...

    @abstractmethod
    def supprimer(self, destinataire_id: int) -> None: ...