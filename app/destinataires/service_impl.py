from sqlalchemy.exc import IntegrityError

from app.core.pagination import Page, PageParams, build_page
from app.destinataires.exceptions import (
    DestinataireIntrouvable,
    DestinataireNonSupprimable,
)
from app.destinataires.mapper import to_entity, to_response
from app.destinataires.models import Destinataire
from app.destinataires.repository import DestinataireRepository
from app.destinataires.schemas import (
    DestinataireCreate,
    DestinataireResponse,
    DestinataireUpdate,
)
from app.destinataires.service import DestinataireService


class DestinataireServiceImpl(DestinataireService):
    def __init__(self, repo: DestinataireRepository):
        self.repo = repo

    def creer(self, data: DestinataireCreate) -> DestinataireResponse:
        destinataire = self.repo.add(to_entity(data))
        self.repo.commit()
        return to_response(destinataire)

    def consulter(self, destinataire_id: int) -> DestinataireResponse:
        return to_response(self._get_ou_404(destinataire_id))

    def lister(self, q: str | None, params: PageParams) -> Page[DestinataireResponse]:
        items, total = self.repo.search(q, params.offset, params.size)
        return build_page([to_response(d) for d in items], total, params)

    def modifier(self, destinataire_id: int, data: DestinataireUpdate) -> DestinataireResponse:
        destinataire = self._get_ou_404(destinataire_id)
        for champ, valeur in data.model_dump().items():
            setattr(destinataire, champ, valeur)
        self.repo.commit()
        return to_response(destinataire)

    def supprimer(self, destinataire_id: int) -> None:
        destinataire = self._get_ou_404(destinataire_id)
        self.repo.delete(destinataire)
        try:
            self.repo.commit()
        except IntegrityError:
            self.repo.rollback()
            raise DestinataireNonSupprimable()

    def _get_ou_404(self, destinataire_id: int) -> Destinataire:
        destinataire = self.repo.get_by_id(destinataire_id)
        if destinataire is None:
            raise DestinataireIntrouvable(destinataire_id)
        return destinataire