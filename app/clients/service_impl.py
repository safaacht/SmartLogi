from sqlalchemy.exc import IntegrityError

from app.clients.exceptions import (
    ClientIntrouvable,
    ClientNonSupprimable,
    EmailClientDejaUtilise,
    ClientLieACompte,
)
from app.clients.mapper import to_entity, to_response
from app.clients.models import ClientExpediteur
from app.clients.repository import ClientRepository
from app.clients.schemas import ClientCreate, ClientResponse, ClientUpdate
from app.clients.service import ClientService
from app.core.exceptions import SDMSException
from app.core.pagination import Page, PageParams, build_page


class ClientServiceImpl(ClientService):
    def __init__(self, repo: ClientRepository):
        self.repo = repo

    def creer(self, data: ClientCreate) -> ClientResponse:
        if self.repo.get_by_email(data.email):
            raise EmailClientDejaUtilise()
        client = self.repo.add(to_entity(data))
        self._commit(EmailClientDejaUtilise())
        return to_response(client)

    def consulter(self, client_id: int) -> ClientResponse:
        return to_response(self._get_ou_404(client_id))

    def lister(self, q: str | None, params: PageParams) -> Page[ClientResponse]:
        clients, total = self.repo.search(q, params.offset, params.size)
        return build_page([to_response(c) for c in clients], total, params)

    def modifier(self, client_id: int, data: ClientUpdate) -> ClientResponse:
        client = self._get_ou_404(client_id)
        autre = self.repo.get_by_email(data.email)
        if autre and autre.id != client.id:
            raise EmailClientDejaUtilise()
        for champ, valeur in data.model_dump().items():
            setattr(client, champ, valeur)
        self._commit(EmailClientDejaUtilise())
        return to_response(client)

    def supprimer(self, client_id: int) -> None:
        client = self._get_ou_404(client_id)
        if client.compte is not None:
            raise ClientLieACompte()
        self.repo.delete(client)
        self._commit(ClientNonSupprimable())

    def _get_ou_404(self, client_id: int) -> ClientExpediteur:
        client = self.repo.get_by_id(client_id)
        if client is None:
            raise ClientIntrouvable(client_id)
        return client

    def _commit(self, erreur_si_conflit: SDMSException) -> None:
        try:
            self.repo.commit()
        except IntegrityError:
            self.repo.rollback()
            raise erreur_si_conflit