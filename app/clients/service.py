from abc import ABC, abstractmethod

from app.clients.schemas import ClientCreate, ClientResponse, ClientUpdate
from app.core.pagination import Page, PageParams


class ClientService(ABC):
    @abstractmethod
    def creer(self, data: ClientCreate) -> ClientResponse: ...

    @abstractmethod
    def consulter(self, client_id: int) -> ClientResponse: ...

    @abstractmethod
    def lister(self, q: str | None, params: PageParams) -> Page[ClientResponse]: ...

    @abstractmethod
    def modifier(self, client_id: int, data: ClientUpdate) -> ClientResponse: ...

    @abstractmethod
    def supprimer(self, client_id: int) -> None: ... 