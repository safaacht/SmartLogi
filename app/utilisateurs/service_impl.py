from sqlalchemy.exc import IntegrityError

from app.clients.service import ClientService
from app.core.pagination import Page, PageParams, build_page
from app.core.security import verify_password
from app.livreurs.service import LivreurService
from app.utilisateurs.exceptions import (
    EmailDejaUtilise,
    FicheDejaLiee,
    LivreurAvecColisEnCours,
    SuppressionDeSoiInterdite,
    UtilisateurIntrouvable,
)
from app.utilisateurs.mapper import to_entity, to_response
from app.utilisateurs.models import RoleUtilisateur, Utilisateur
from app.utilisateurs.repository import UtilisateurRepository
from app.utilisateurs.schemas import UtilisateurCreate, UtilisateurResponse
from app.utilisateurs.service import UtilisateurService


class UtilisateurServiceImpl(UtilisateurService):
    def __init__(
        self,
        repo: UtilisateurRepository,
        client_service: ClientService,
        livreur_service: LivreurService,
    ):
        self.repo = repo
        self.client_service = client_service
        self.livreur_service = livreur_service

    def creer(self, data: UtilisateurCreate) -> UtilisateurResponse:
        if self.repo.get_by_email(data.email):
            raise EmailDejaUtilise()

        # 404 si la fiche n'existe pas
        if data.id_livreur is not None:
            self.livreur_service.consulter(data.id_livreur)
        if data.id_client_expediteur is not None:
            self.client_service.consulter(data.id_client_expediteur)

        fiche = data.id_livreur or data.id_client_expediteur
        if fiche and self.repo.get_by_fiche(data.id_livreur, data.id_client_expediteur):
            raise FicheDejaLiee()

        utilisateur = self.repo.add(to_entity(data))
        try:
            self.repo.commit()
        except IntegrityError:  # deux créations en même temps
            self.repo.rollback()
            raise EmailDejaUtilise()
        return to_response(utilisateur)

    def consulter(self, utilisateur_id: int) -> UtilisateurResponse:
        return to_response(self._get_ou_404(utilisateur_id))

    def lister(
        self, role: RoleUtilisateur | None, params: PageParams
    ) -> Page[UtilisateurResponse]:
        items, total = self.repo.search(role, params.offset, params.size)
        return build_page([to_response(u) for u in items], total, params)

    def supprimer(self, utilisateur_id: int, id_connecte: int) -> None:
        utilisateur = self._get_ou_404(utilisateur_id)
        if utilisateur.id == id_connecte:
            raise SuppressionDeSoiInterdite()
        if (
            utilisateur.id_livreur is not None
            and self.livreur_service.compter_colis_non_livres(utilisateur.id_livreur) > 0
        ):
            raise LivreurAvecColisEnCours()
        self.repo.delete(utilisateur)  # la fiche métier n'est pas supprimée
        self.repo.commit()

    def authentifier(self, email: str, mot_de_passe: str) -> UtilisateurResponse | None:
        utilisateur = self.repo.get_by_email(email)
        if utilisateur is None or not verify_password(
            mot_de_passe, utilisateur.mot_de_passe_hash
        ):
            return None
        return to_response(utilisateur)

    def _get_ou_404(self, utilisateur_id: int) -> Utilisateur:
        utilisateur = self.repo.get_by_id(utilisateur_id)
        if utilisateur is None:
            raise UtilisateurIntrouvable(utilisateur_id)
        return utilisateur
