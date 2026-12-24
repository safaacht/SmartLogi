from app.core.security import hash_password
from app.utilisateurs.models import Utilisateur
from app.utilisateurs.schemas import UtilisateurCreate, UtilisateurResponse


def to_entity(data: UtilisateurCreate) -> Utilisateur:
    return Utilisateur(
        email=data.email.lower(),
        mot_de_passe_hash=hash_password(data.mot_de_passe),
        role=data.role,
        id_livreur=data.id_livreur,
        id_client_expediteur=data.id_client_expediteur,
    )


def to_response(utilisateur: Utilisateur) -> UtilisateurResponse:
    return UtilisateurResponse.model_validate(utilisateur)
