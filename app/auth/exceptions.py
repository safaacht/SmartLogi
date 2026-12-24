from app.core.exceptions import ForbiddenError, UnauthorizedError


class IdentifiantsInvalides(UnauthorizedError):
    def __init__(self):
        # Même message pour un email inconnu et un mauvais mot de passe
        super().__init__("Email ou mot de passe incorrect")


class JetonInvalide(UnauthorizedError):
    def __init__(self):
        super().__init__("Jeton absent, invalide ou expiré")


class RoleInterdit(ForbiddenError):
    def __init__(self):
        super().__init__("Votre rôle ne permet pas cette action")


class FicheDUnAutre(ForbiddenError):
    def __init__(self):
        super().__init__("Vous ne pouvez agir que sur votre propre fiche")
