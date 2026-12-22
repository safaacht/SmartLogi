from abc import ABC , abstractmethod

from app.core.pagination import Page, PageParams
from app.zones.schemas  import ZoneCreate , ZoneResponse ,ZoneUpdate

class ZoneService(ABC):
    @abstractmethod
    def creer(self, data:ZoneCreate) -> ZoneResponse : ...

    @abstractmethod
    def consulter(self, zone_id: int) -> ZoneResponse: ...

    @abstractmethod
    def lister(self, q: str | None, params: PageParams) -> Page[ZoneResponse]: ...

    @abstractmethod
    def modifier(self, zone_id: int, data: ZoneUpdate) -> ZoneResponse: ...

    @abstractmethod
    def supprimer(self, zone_id: int) -> None: ...