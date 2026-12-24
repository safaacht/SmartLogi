from abc import ABC, abstractmethod

from app.utilisateurs.schemas import TokenResponse, UtilisateurResponse


class AuthService(ABC):
    @abstractmethod
    def connecter(self, email: str, mot_de_passe: str) -> TokenResponse: ...

    @abstractmethod
    def utilisateur_du_jeton(self, jeton: str | None) -> UtilisateurResponse: ...
