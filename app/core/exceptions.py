class SDMSException(Exception):
    """Classe mère de toutes les exceptions métier."""

    status_code = 500
    code = "SDMS_ERROR"
    default_message = "Erreur interne du serveur"

    def __init__(self, message: str | None = None):
        self.message = message or self.default_message
        super().__init__(self.message)


class NotFoundError(SDMSException):
    status_code = 404
    code = "NOT_FOUND"
    default_message = "Ressource introuvable"


class ConflictError(SDMSException):
    status_code = 409
    code = "CONFLICT"
    default_message = "Conflit avec l'état actuel de la ressource"


class ForbiddenError(SDMSException):
    status_code = 403
    code = "FORBIDDEN"
    default_message = "Accès interdit"


class UnprocessableError(SDMSException):
    status_code = 422
    code = "UNPROCESSABLE"
    default_message = "Données invalides"

class UnauthorizedError(SDMSException):
    status_code = 401
    code = "UNAUTHORIZED"
    default_message = "Authentification requise"
