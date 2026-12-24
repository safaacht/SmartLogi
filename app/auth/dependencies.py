from fastapi import Depends, Path
from fastapi.security import OAuth2PasswordBearer

from app.auth.exceptions import FicheDUnAutre, RoleInterdit
from app.auth.service import AuthService
from app.auth.service_impl import AuthServiceImpl
from app.utilisateurs.dependencies import get_utilisateur_service
from app.utilisateurs.models import RoleUtilisateur
from app.utilisateurs.schemas import UtilisateurResponse
from app.utilisateurs.service import UtilisateurService

# auto_error=False : c'est notre code qui refuse, avec notre format d'erreur
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login", auto_error=False)


def get_auth_service(
    utilisateur_service: UtilisateurService = Depends(get_utilisateur_service),
) -> AuthService:
    return AuthServiceImpl(utilisateur_service)


def get_utilisateur_connecte(
    jeton: str | None = Depends(oauth2_scheme),
    service: AuthService = Depends(get_auth_service),
) -> UtilisateurResponse:
    return service.utilisateur_du_jeton(jeton)


def get_gestionnaire(
    utilisateur: UtilisateurResponse = Depends(get_utilisateur_connecte),
) -> UtilisateurResponse:
    if utilisateur.role != RoleUtilisateur.GESTIONNAIRE:
        raise RoleInterdit()
    return utilisateur


def get_gestionnaire_ou_client(
    utilisateur: UtilisateurResponse = Depends(get_utilisateur_connecte),
) -> UtilisateurResponse:
    if utilisateur.role not in (RoleUtilisateur.GESTIONNAIRE, RoleUtilisateur.CLIENT):
        raise RoleInterdit()
    return utilisateur


def get_livreur_proprietaire(
    livreur_id: int = Path(),
    utilisateur: UtilisateurResponse = Depends(get_utilisateur_connecte),
) -> UtilisateurResponse:
    if utilisateur.role != RoleUtilisateur.LIVREUR:
        raise RoleInterdit()
    if utilisateur.id_livreur != livreur_id:
        raise FicheDUnAutre()
    return utilisateur


def get_client_proprietaire(
    client_id: int = Path(),
    utilisateur: UtilisateurResponse = Depends(get_utilisateur_connecte),
) -> UtilisateurResponse:
    if utilisateur.role != RoleUtilisateur.CLIENT:
        raise RoleInterdit()
    if utilisateur.id_client_expediteur != client_id:
        raise FicheDUnAutre()
    return utilisateur
