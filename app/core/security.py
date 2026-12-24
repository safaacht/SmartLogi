from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.core.config import settings

ALGORITHME = "HS256"


def hash_password(mot_de_passe: str) -> str:
    return bcrypt.hashpw(mot_de_passe.encode(), bcrypt.gensalt()).decode()


def verify_password(mot_de_passe: str, mot_de_passe_hash: str) -> bool:
    octets = mot_de_passe.encode()
    if len(octets) > 72:  # limite de bcrypt
        return False
    return bcrypt.checkpw(octets, mot_de_passe_hash.encode())


def create_access_token(utilisateur_id: int, role: str) -> str:
    maintenant = datetime.now(timezone.utc)
    contenu = {
        "sub": str(utilisateur_id),
        "role": role,
        "iat": maintenant,
        "exp": maintenant + timedelta(minutes=settings.jwt_expire_minutes),
    }
    return jwt.encode(contenu, settings.jwt_secret_key, algorithm=ALGORITHME)


def decode_access_token(jeton: str) -> dict:
    """Lève jwt.InvalidTokenError si la signature, l'expiration ou le contenu est faux."""
    return jwt.decode(
        jeton,
        settings.jwt_secret_key,
        algorithms=[ALGORITHME],
        options={"require": ["sub", "exp"]},
    )
