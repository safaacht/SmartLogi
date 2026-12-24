from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.auth.dependencies import get_auth_service, get_utilisateur_connecte
from app.auth.service import AuthService
from app.utilisateurs.schemas import TokenResponse, UtilisateurResponse

router = APIRouter(prefix="/auth", tags=["Authentification"])


@router.post("/login", response_model=TokenResponse)
def se_connecter(
    formulaire: OAuth2PasswordRequestForm = Depends(),
    service: AuthService = Depends(get_auth_service),
):
    # Le champ "username" du formulaire OAuth2 contient l'email
    return service.connecter(formulaire.username, formulaire.password)


@router.get("/me", response_model=UtilisateurResponse)
def mon_compte(utilisateur: UtilisateurResponse = Depends(get_utilisateur_connecte)):
    return utilisateur
