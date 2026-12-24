from sqlalchemy.exc import IntegrityError

from app.core.pagination import Page, PageParams, build_page
from app.livreurs.exceptions import LivreurIntrouvable, LivreurNonSupprimable ,ZoneLivreurNonModifiable , LivreurLieACompte
from app.livreurs.mapper import to_entity, to_response
from app.livreurs.models import Livreur
from app.livreurs.repository import LivreurRepository
from app.livreurs.schemas import LivreurCreate, LivreurResponse, LivreurUpdate
from app.livreurs.service import LivreurService
from app.zones.service import ZoneService


class LivreurServiceImpl(LivreurService):
    def __init__(self, repo: LivreurRepository, zone_service: ZoneService):
        self.repo = repo
        self.zone_service = zone_service

    def creer(self, data: LivreurCreate) -> LivreurResponse:
        # Lève ZoneIntrouvable (404) si la zone n'existe pas
        self.zone_service.consulter(data.id_zone)
        livreur = self.repo.add(to_entity(data))
        self.repo.commit()
        return to_response(livreur)

    def consulter(self, livreur_id: int) -> LivreurResponse:
        return to_response(self._get_ou_404(livreur_id))

    def lister(
        self, q: str | None, zone_id: int | None, params: PageParams
    ) -> Page[LivreurResponse]:
        livreurs, total = self.repo.search(q, zone_id, params.offset, params.size)
        return build_page([to_response(l) for l in livreurs], total, params)

    def modifier(self, livreur_id: int, data: LivreurUpdate) -> LivreurResponse:
        livreur = self._get_ou_404(livreur_id)
        if data.id_zone != livreur.id_zone:
            self.zone_service.consulter(data.id_zone)
            if data.id_zone != livreur.id_zone:
                self.zone_service.consulter(data.id_zone)
            if self.repo.compter_colis_non_livres(livreur.id) > 0:
                raise ZoneLivreurNonModifiable()
        for champ, valeur in data.model_dump().items():
            setattr(livreur, champ, valeur)
        self.repo.commit()
        return to_response(livreur)

    def supprimer(self, livreur_id: int) -> None:
        livreur = self._get_ou_404(livreur_id)
        if livreur.compte is not None:
            raise LivreurLieACompte()
        self.repo.delete(livreur)
        try:
            self.repo.commit()
        except IntegrityError:
            self.repo.rollback()
            raise LivreurNonSupprimable()

    def _get_ou_404(self, livreur_id: int) -> Livreur:
        livreur = self.repo.get_by_id(livreur_id)
        if livreur is None:
            raise LivreurIntrouvable(livreur_id)
        return livreur


    def compter_colis_non_livres(self, livreur_id: int) -> int:
        return self.repo.compter_colis_non_livres(livreur_id)