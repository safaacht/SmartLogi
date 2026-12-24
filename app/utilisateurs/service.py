from abc import ABC, abstractmethod

from app.core.pagination import Page, PageParams
from app.utilisateurs.models import RoleUtilisateur
from app.utilisateurs.schemas import UtilisateurCreate, UtilisateurResponse


class UtilisateurService(ABC):
    @abstractmethod
    def creer(self, data: UtilisateurCreate) -> UtilisateurResponse: ...

    @abstractmethod
    def consulter(self, utilisateur_id: int) -> UtilisateurResponse: ...

    @abstractmethod
    def lister(
        self, role: RoleUtilisateur | None, params: PageParams
    ) -> Page[UtilisateurResponse]: ...

    @abstractmethod
    def supprimer(self, utilisateur_id: int, id_connecte: int) -> None: ...

    @abstractmethod
    def authentifier(self, email: str, mot_de_passe: str) -> UtilisateurResponse | None: ...
