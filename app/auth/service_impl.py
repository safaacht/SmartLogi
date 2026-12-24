import jwt

from app.auth.exceptions import IdentifiantsInvalides, JetonInvalide
from app.auth.service import AuthService
from app.core.security import create_access_token, decode_access_token
from app.utilisateurs.exceptions import UtilisateurIntrouvable
from app.utilisateurs.schemas import TokenResponse, UtilisateurResponse
from app.utilisateurs.service import UtilisateurService


class AuthServiceImpl(AuthService):
    def __init__(self, utilisateur_service: UtilisateurService):
        self.utilisateur_service = utilisateur_service

    def connecter(self, email: str, mot_de_passe: str) -> TokenResponse:
        utilisateur = self.utilisateur_service.authentifier(email, mot_de_passe)
        if utilisateur is None:
            raise IdentifiantsInvalides()
        jeton = create_access_token(utilisateur.id, utilisateur.role.value)
        return TokenResponse(access_token=jeton)

    def utilisateur_du_jeton(self, jeton: str | None) -> UtilisateurResponse:
        if not jeton:
            raise JetonInvalide()
        try:
            utilisateur_id = int(decode_access_token(jeton)["sub"])
            # Relu en base à chaque requête : un compte supprimé est refusé tout de suite
            return self.utilisateur_service.consulter(utilisateur_id)
        except (jwt.InvalidTokenError, ValueError, UtilisateurIntrouvable):
            raise JetonInvalide()
