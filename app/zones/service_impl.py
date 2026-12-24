from sqlalchemy.exc import IntegrityError

from app.core.exceptions import SDMSException
from app.core.pagination import Page, PageParams, build_page
from app.zones.exceptions import (
    CodePostalDejaUtilise,
    ZoneIntrouvable,
    ZoneNonSupprimable,
)
from app.zones.mapper import to_entity, to_response
from app.zones.models import Zone
from app.zones.repository import ZoneRepository
from app.zones.schemas import ZoneCreate, ZoneResponse, ZoneUpdate
from app.zones.service import ZoneService


class ZoneServiceImpl(ZoneService) :
    def __init__(self, repo: ZoneRepository):
        self.repo = repo

    def creer(self, data : ZoneCreate) -> ZoneResponse:
        if self.repo.get_by_code_postal(data.code_postal) :
            raise CodePostalDejaUtilise

        zone = self.repo.add(to_entity(data))
        self._commit(CodePostalDejaUtilise())
        return to_response(zone)

    def consulter(self, zone_id : int) -> ZoneResponse:
        return to_response(self._get_ou_404(zone_id))

    def lister(self, q: str | None, params: PageParams) -> Page[ZoneResponse]:
        zones, total = self.repo.search(q, params.offset, params.size)
        return build_page([to_response(z) for z in zones], total, params) 

    def modifier ( self , zone_id = int , data = ZoneUpdate) -> ZoneResponse :
        zone = self._get_ou_404(zone_id)
        autre = self.repo.get_by_code_postal(data.code_postal)

        if autre and autre.id != zone.id :
            raise CodePostalDejaUtilise()

        zone.nom = data.nom
        zone.code_postal = data.code_postal

        self._commit(CodePostalDejaUtilise())
        return to_response(zone)


    def supprimer(self ,zone_id: int) -> None :
        zone = self._get_ou_404(zone_id)
        self.repo.delete(zone)
        self._commit(ZoneNonSupprimable())


    def _get_ou_404(self,zone_id : int) -> Zone :
        zone = self.repo.get_by_id(zone_id)

        if zone is None:
            raise ZoneIntrouvable(zone_id)
        return zone

    def _commit(self, erreur_si_conflit : SDMSException) -> None :
        try :
            self.repo.commit()
            
        except IntegrityError :
            self.repo.rollback()
            raise erreur_si_conflit